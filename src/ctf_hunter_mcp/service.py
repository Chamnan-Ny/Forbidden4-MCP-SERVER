"""Stateful TCP/TLS service sessions and multi-stage campaign solving.

Many Jeopardy challenges are not a single offline artifact: the target is a
live service that sends a prompt, expects an answer, and moves to the next
stage.  This module keeps the connection alive across calls, parses stage
fields, runs the supplied per-stage solver, and records the whole campaign.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import shlex
import socket
import ssl
import subprocess
import sys
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .db import Database, utc_now
from .envsafe import child_env
from .flags import find_flags

LOG = logging.getLogger(__name__)

DEFAULT_PROMPT_REGEX = r"APPLE\?"
DEFAULT_FIELDS = {
    "WRAP": r"WRAP\s+([0-9a-fA-F]+)",
    "TARGET": r"TARGET\s+([0-9a-fA-F]+)",
}
DEFAULT_FLAG_REGEX = r"[A-Za-z][A-Za-z0-9_]{1,30}\{[^{}\r\n]{4,512}\}"


class ServiceError(ValueError):
    """Raised for invalid service/session requests."""


@dataclass
class ServiceSession:
    id: str
    host: str
    port: int
    tls: bool = True
    timeout: float = 10.0
    server_hostname: str = ""
    verify_tls: bool = False
    challenge_id: str = ""
    sock: socket.socket | None = None
    buffer: bytes = b""
    transcript: list[dict[str, Any]] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    last_activity: float = field(default_factory=time.time)
    lock: threading.RLock = field(default_factory=threading.RLock)

    def connect(self) -> None:
        with self.lock:
            self.close()
            raw = socket.create_connection((self.host, self.port), timeout=self.timeout)
            raw.settimeout(self.timeout)
            if self.tls:
                ctx = ssl.create_default_context()
                if not self.verify_tls:
                    ctx.check_hostname = False
                    ctx.verify_mode = ssl.CERT_NONE
                self.sock = ctx.wrap_socket(
                    raw, server_hostname=self.server_hostname or self.host
                )
            else:
                self.sock = raw
            self.buffer = b""
            self.last_activity = time.time()

    def close(self) -> None:
        sock = self.sock
        self.sock = None
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                sock.close()
            except OSError:
                pass

    @property
    def connected(self) -> bool:
        return self.sock is not None

    def _recv(self, timeout: float, max_bytes: int) -> bytes:
        if self.sock is None:
            raise ServiceError("session is not connected")
        remaining = max(0.05, float(timeout))
        self.sock.settimeout(remaining)
        try:
            chunk = self.sock.recv(min(65536, max(1024, max_bytes)))
        except socket.timeout:
            return b""
        except OSError as exc:
            self.close()
            raise ServiceError(f"connection failed: {exc}") from exc
        if not chunk:
            self.close()
            return b""
        self.last_activity = time.time()
        if len(self.buffer) + len(chunk) > max_bytes * 4:
            raise ServiceError("service output exceeded the session buffer limit")
        self.transcript.append(
            {"dir": "recv", "time": utc_now(), "data": chunk[:20000].decode("utf-8", "replace")}
        )
        return chunk

    def read_until(
        self,
        pattern: str = "",
        *,
        timeout: float | None = None,
        max_bytes: int = 1_000_000,
    ) -> tuple[bytes, bool]:
        """Read until a regex pattern matches; consume through the match.

        An empty pattern returns the currently buffered data (if any) and then
        reads once.  Leftover bytes after the match stay buffered for the next
        read.
        """
        deadline = time.time() + (self.timeout if timeout is None else float(timeout))
        compiled = re.compile(pattern.encode()) if pattern else None
        with self.lock:
            while True:
                if compiled is not None:
                    match = compiled.search(self.buffer)
                    if match:
                        end = match.end()
                        data, self.buffer = self.buffer[:end], self.buffer[end:]
                        return data, True
                elif self.buffer:
                    data, self.buffer = self.buffer, b""
                    return data, True
                remaining = deadline - time.time()
                if remaining <= 0:
                    data = self.buffer
                    self.buffer = b""
                    return data, False
                chunk = self._recv(remaining, max_bytes)
                if not chunk and self.sock is None:
                    data = self.buffer
                    self.buffer = b""
                    return data, False
                self.buffer += chunk

    def read_until_any(
        self,
        patterns: list[str],
        *,
        timeout: float | None = None,
        max_bytes: int = 1_000_000,
    ) -> tuple[bytes, str, bool]:
        """Read until the earliest of several regexes matches."""
        deadline = time.time() + (self.timeout if timeout is None else float(timeout))
        compiled = [(name, re.compile(name.encode())) for name in patterns if name]
        with self.lock:
            while True:
                best: tuple[int, int, str] | None = None
                for name, pattern in compiled:
                    match = pattern.search(self.buffer)
                    if match and (best is None or match.end() < best[0]):
                        best = (match.end(), match.start(), name)
                if best is not None:
                    end = best[0]
                    data, self.buffer = self.buffer[:end], self.buffer[end:]
                    return data, best[2], True
                remaining = deadline - time.time()
                if remaining <= 0:
                    data = self.buffer
                    self.buffer = b""
                    return data, "", False
                chunk = self._recv(remaining, max_bytes)
                if not chunk and self.sock is None:
                    data = self.buffer
                    self.buffer = b""
                    return data, "", False
                self.buffer += chunk

    def send(self, data: bytes) -> int:
        if self.sock is None:
            raise ServiceError("session is not connected")
        with self.lock:
            try:
                self.sock.sendall(data)
            except OSError as exc:
                self.close()
                raise ServiceError(f"send failed: {exc}") from exc
            self.last_activity = time.time()
            self.transcript.append(
                {"dir": "send", "time": utc_now(), "data": data[:20000].decode("utf-8", "replace")}
            )
            return len(data)

    def info(self) -> dict[str, Any]:
        return {
            "session_id": self.id,
            "host": self.host,
            "port": self.port,
            "tls": self.tls,
            "connected": self.connected,
            "challenge_id": self.challenge_id,
            "buffered_bytes": len(self.buffer),
            "created_at": self.created_at,
            "last_activity": self.last_activity,
            "transcript_events": len(self.transcript),
        }


class ServiceSessionManager:
    def __init__(self) -> None:
        self._sessions: dict[str, ServiceSession] = {}
        self._lock = threading.RLock()

    def open(
        self,
        host: str,
        port: int,
        *,
        tls: bool = True,
        timeout: float = 10.0,
        server_hostname: str = "",
        verify_tls: bool = False,
        challenge_id: str = "",
    ) -> ServiceSession:
        host = (host or "").strip()
        if not host:
            raise ServiceError("host is required")
        if not (0 < int(port) < 65536):
            raise ServiceError("port must be 1-65535")
        session = ServiceSession(
            id=f"svc_{uuid.uuid4().hex[:10]}",
            host=host,
            port=int(port),
            tls=bool(tls),
            timeout=max(0.1, float(timeout)),
            server_hostname=server_hostname or host,
            verify_tls=bool(verify_tls),
            challenge_id=challenge_id,
        )
        session.connect()
        with self._lock:
            self._sessions[session.id] = session
        return session

    def get(self, session_id: str) -> ServiceSession:
        with self._lock:
            session = self._sessions.get(session_id)
        if session is None:
            raise ServiceError(f"unknown service session: {session_id}")
        return session

    def close(self, session_id: str) -> bool:
        with self._lock:
            session = self._sessions.pop(session_id, None)
        if session is None:
            return False
        session.close()
        return True

    def close_all(self) -> int:
        with self._lock:
            sessions = list(self._sessions.values())
            self._sessions.clear()
        for session in sessions:
            session.close()
        return len(sessions)

    def list(self) -> list[dict[str, Any]]:
        with self._lock:
            return [session.info() for session in self._sessions.values()]


class PwnSessionAdapter:
    """Adapt the existing pwn session to the regex/read-until campaign API."""

    def __init__(self, session: Any) -> None:
        self.session = session

    @property
    def id(self) -> str:
        return str(self.session.id)

    @property
    def host(self) -> str:
        return str(self.session.host)

    @property
    def port(self) -> int:
        return int(self.session.port)

    @property
    def challenge_id(self) -> str:
        return str(self.session.challenge_id or "")

    @property
    def buffer(self) -> bytes:
        return bytes(self.session.buf)

    @property
    def connected(self) -> bool:
        return not bool(getattr(self.session, "closed", False))

    def info(self) -> dict[str, Any]:
        return self.session.info()

    def close(self) -> None:
        self.session.close()

    def connect(self) -> None:
        raise ServiceError("pwn sessions cannot be reconnected in place; reopen with pwn_open")

    def send(self, data: bytes) -> int:
        return self.session.send(data)

    def _match(self, compiled: list[tuple[str, re.Pattern[bytes]]], timeout: float | None):
        deadline = time.time() + (self.session.timeout if timeout is None else float(timeout))
        with self.session.lock:
            while True:
                best = None
                for name, pattern in compiled:
                    match = pattern.search(bytes(self.session.buf))
                    if match and (best is None or match.end() < best[0]):
                        best = (match.end(), name)
                if best is not None:
                    end, name = best
                    data = bytes(self.session.buf[:end])
                    del self.session.buf[:end]
                    return data, name, True
                remaining = deadline - time.time()
                if remaining <= 0:
                    data = bytes(self.session.buf)
                    self.session.buf.clear()
                    return data, "", False
                try:
                    self.session._fill(remaining)
                except TimeoutError:
                    data = bytes(self.session.buf)
                    self.session.buf.clear()
                    return data, "", False
                except EOFError:
                    data = bytes(self.session.buf)
                    self.session.buf.clear()
                    return data, "", False

    def read_until(self, pattern: str = "", *, timeout: float | None = None, max_bytes: int = 1_000_000):
        if not pattern:
            with self.session.lock:
                data = bytes(self.session.buf)
                self.session.buf.clear()
            return data, bool(data)
        data, _, matched = self._match([("pattern", re.compile(pattern.encode()))], timeout)
        return data, matched

    def read_until_any(self, patterns: list[str], *, timeout: float | None = None, max_bytes: int = 1_000_000):
        compiled = [(name, re.compile(name.encode())) for name in patterns if name]
        return self._match(compiled, timeout)


_SERVICE_MANAGER = ServiceSessionManager()


def get_service_manager() -> ServiceSessionManager:
    return _SERVICE_MANAGER


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-")[:60] or "technique"


def _find_answer(output: str) -> str:
    text = (output or "").strip()
    if not text:
        return ""
    for line in reversed(text.splitlines()):
        line = line.strip()
        if not line:
            continue
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            data = None
        if isinstance(data, dict):
            for key in ("answer", "apple", "value", "response"):
                if data.get(key):
                    return str(data[key]).strip()
        if isinstance(data, str):
            return data.strip()
        return line
    return ""


def _parse_fields(prompt: str, fields: dict[str, str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for name, pattern in fields.items():
        try:
            matches = re.findall(pattern, prompt, flags=re.MULTILINE)
        except re.error as exc:
            raise ServiceError(f"invalid field regex for {name}: {exc}") from exc
        if not matches:
            continue
        value = matches[-1]
        if isinstance(value, tuple):
            value = next((item for item in value if item), "")
        parsed[name] = str(value)
    return parsed


@dataclass
class CampaignState:
    id: str
    challenge_id: str
    session_id: str
    status: str = "running"
    stages_done: int = 0
    stages_total: int = 0
    flag: str = ""
    error: str = ""
    transcript: list[dict[str, Any]] = field(default_factory=list)
    started_at: float = field(default_factory=time.time)
    finished_at: float = 0.0
    stop_event: threading.Event = field(default_factory=threading.Event)
    thread: threading.Thread | None = None
    config: dict[str, Any] = field(default_factory=dict)

    def info(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "campaign_id": self.id,
            "challenge_id": self.challenge_id,
            "session_id": self.session_id,
            "status": self.status,
            "stages_done": self.stages_done,
            "stages_total": self.stages_total,
            "flag": self.flag,
            "error": self.error,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "events": len(self.transcript),
        }


class CampaignManager:
    def __init__(self) -> None:
        self._campaigns: dict[str, CampaignState] = {}
        self._lock = threading.RLock()

    def get(self, campaign_id: str) -> CampaignState:
        with self._lock:
            state = self._campaigns.get(campaign_id)
        if state is None:
            raise ServiceError(f"unknown campaign: {campaign_id}")
        return state

    def active_ids(self) -> set[str]:
        """Campaign ids that still have a live worker in this process."""
        with self._lock:
            return {
                campaign_id
                for campaign_id, state in self._campaigns.items()
                if not state.finished_at
            }

    def list(self, challenge_id: str = "") -> list[dict[str, Any]]:
        with self._lock:
            states = list(self._campaigns.values())
        if challenge_id:
            states = [state for state in states if state.challenge_id == challenge_id]
        return [state.info() for state in states]

    def stop(self, campaign_id: str, db: Database | None = None) -> dict[str, Any]:
        try:
            state = self.get(campaign_id)
        except ServiceError:
            # The campaign may be persisted from an earlier process. Mark it
            # stopped rather than reporting an unreachable id.
            if db is None:
                raise
            record = db.get_campaign(campaign_id)
            if not record:
                raise
            updated = db.update_campaign(
                campaign_id,
                status="stopped",
                error="stop requested; no live worker in this process",
            )
            return updated or record
        state.stop_event.set()
        return state.info()

    def start(
        self,
        *,
        db: Database,
        challenge: dict | None,
        host: str,
        port: int,
        tls: bool,
        server_hostname: str,
        verify_tls: bool,
        session_id: str,
        prompt_regex: str,
        fields: dict[str, str],
        solver_code: str,
        solver_path: str,
        solver_command: str,
        solver_timeout: float,
        answer_format: str,
        max_stages: int,
        per_stage_timeout: float,
        overall_timeout: float,
        flag_regex: str,
        allow_execution: bool,
        reconnect: bool,
        dry_run: bool,
        background: bool,
    ) -> dict[str, Any]:
        challenge_id = str((challenge or {}).get("id") or "")
        if not session_id and not host:
            raise ServiceError("provide session_id or host/port")
        if not dry_run and not (solver_code or solver_path or solver_command):
            raise ServiceError("provide solver_code, solver_path, or solver_command (or dry_run=true)")
        if not dry_run and not allow_execution:
            raise ServiceError("allow_execution=true is required to run a solver")
        # Campaigns from a previous process can never resume (their socket and
        # worker thread are gone), so mark them interrupted before starting.
        db.recover_interrupted_campaigns(self.active_ids())
        session: ServiceSession | PwnSessionAdapter | None = None
        if session_id:
            try:
                session = get_service_manager().get(session_id)
            except ServiceError:
                from .pwn_ops import session_manager

                session = PwnSessionAdapter(session_manager().get(session_id))
        else:
            session = get_service_manager().open(
                host,
                port,
                tls=tls,
                timeout=per_stage_timeout,
                server_hostname=server_hostname,
                verify_tls=verify_tls,
                challenge_id=challenge_id,
            )
        state = CampaignState(
            id=f"camp_{uuid.uuid4().hex[:10]}",
            challenge_id=challenge_id,
            session_id=session.id,
            stages_total=max(0, int(max_stages)),
            config={
                "prompt_regex": prompt_regex,
                "fields": fields,
                "answer_format": answer_format,
                "per_stage_timeout": per_stage_timeout,
                "overall_timeout": overall_timeout,
                "flag_regex": flag_regex,
                "dry_run": dry_run,
            },
        )
        if challenge_id:
            db.create_campaign(
                challenge_id,
                stages_total=max(0, int(max_stages)),
                campaign_id=state.id,
            )
        with self._lock:
            self._campaigns[state.id] = state

        def runner() -> None:
            try:
                self._run(
                    state,
                    session=session,
                    db=db,
                    challenge=challenge,
                    solver_code=solver_code,
                    solver_path=solver_path,
                    solver_command=solver_command,
                    solver_timeout=solver_timeout,
                    prompt_regex=prompt_regex,
                    fields=fields,
                    answer_format=answer_format,
                    max_stages=max_stages,
                    per_stage_timeout=per_stage_timeout,
                    overall_timeout=overall_timeout,
                    flag_regex=flag_regex,
                    reconnect=reconnect,
                    dry_run=dry_run,
                    owns_session=not bool(session_id),
                )
            except Exception as exc:  # pragma: no cover - defensive
                LOG.exception("campaign %s failed", state.id)
                state.status = "failed"
                state.error = f"{type(exc).__name__}: {exc}"
                state.finished_at = time.time()
                if challenge_id:
                    db.update_campaign(
                        state.id, status="failed", error=state.error
                    )

        if background:
            thread = threading.Thread(target=runner, name=f"campaign-{state.id}", daemon=True)
            state.thread = thread
            thread.start()
            return {"ok": True, "campaign_id": state.id, "status": "running", "campaign": state.info()}
        runner()
        return {"ok": state.status != "failed", "campaign_id": state.id, "campaign": state.info()}

    def _run(
        self,
        state: CampaignState,
        *,
        session: ServiceSession | PwnSessionAdapter,
        db: Database,
        challenge: dict | None,
        solver_code: str,
        solver_path: str,
        solver_command: str,
        solver_timeout: float,
        prompt_regex: str,
        fields: dict[str, str],
        answer_format: str,
        max_stages: int,
        per_stage_timeout: float,
        overall_timeout: float,
        flag_regex: str,
        reconnect: bool,
        dry_run: bool,
        owns_session: bool,
    ) -> None:
        challenge_id = state.challenge_id
        workspace = Path(challenge["workspace"]) if challenge else None
        solver_file = ""
        if solver_code:
            if workspace is None:
                raise ServiceError("challenge_id is required when using solver_code")
            solver_dir = workspace / "solver"
            solver_dir.mkdir(parents=True, exist_ok=True)
            path = solver_dir / "campaign_solver.py"
            path.write_text(solver_code, encoding="utf-8")
            solver_file = str(path)
        elif solver_path:
            candidate = Path(solver_path).expanduser()
            if not candidate.is_absolute() and workspace is not None:
                candidate = workspace / candidate
            candidate = candidate.resolve()
            if not candidate.is_file():
                raise ServiceError(f"solver_path not found: {candidate}")
            if workspace is not None and not str(candidate).startswith(str(workspace.resolve()) + os.sep):
                raise ServiceError("solver_path must be inside the challenge workspace")
            solver_file = str(candidate)
        command = shlex.split(solver_command) if solver_command else []
        if len(command) > 64:
            raise ServiceError("solver_command has too many arguments")
        if solver_command and len(solver_command) > 8000:
            raise ServiceError("solver_command is too long")
        if solver_file and not command:
            command = [sys.executable, solver_file]
        if command and not allow_exec(command[0], command):
            raise ServiceError(
                f"solver executable is not usable: {command[0]} "
                "(inline shell evaluation is refused; pass a script file)"
            )

        overall_deadline = time.time() + float(overall_timeout)
        stage = 0
        flag_pattern = re.compile(flag_regex or DEFAULT_FLAG_REGEX)
        prompt_pattern = prompt_regex or DEFAULT_PROMPT_REGEX
        next_prompt = b""
        try:
            while not state.stop_event.is_set():
                stage += 1
                if max_stages and stage > max_stages:
                    break
                if time.time() > overall_deadline:
                    raise ServiceError("overall campaign timeout reached")

                if next_prompt:
                    prompt_bytes, matched = next_prompt, True
                    next_prompt = b""
                else:
                    try:
                        prompt_bytes, matched = session.read_until(
                            prompt_pattern, timeout=per_stage_timeout
                        )
                    except ServiceError:
                        if not reconnect:
                            raise
                        session.connect()
                        prompt_bytes, matched = session.read_until(
                            prompt_pattern, timeout=per_stage_timeout
                        )
                prompt = prompt_bytes.decode("utf-8", "replace")
                state.transcript.append({"stage": stage, "event": "prompt", "data": prompt[-4000:]})
                if not matched and not prompt:
                    raise ServiceError(f"no prompt for stage {stage}")
                parsed = _parse_fields(prompt, fields or DEFAULT_FIELDS)
                if dry_run:
                    if challenge_id:
                        db.upsert_stage(
                            challenge_id,
                            stage,
                            campaign_id=state.id,
                            status="inspected",
                            prompt=prompt,
                            fields=parsed,
                        )
                    state.status = "inspected"
                    state.stages_done = stage
                    state.finished_at = time.time()
                    return
                if not parsed:
                    raise ServiceError(f"no fields parsed from stage {stage} prompt")

                started = time.monotonic()
                payload = json.dumps(
                    {
                        "stage": stage,
                        "prompt": prompt,
                        "fields": parsed,
                        "challenge_id": challenge_id,
                        "campaign_id": state.id,
                    }
                )
                env = child_env()
                for key, value in parsed.items():
                    env[f"FIELD_{_slug(key).upper().replace('-', '_')}"] = value
                try:
                    proc = subprocess.run(
                        command,
                        input=payload,
                        capture_output=True,
                        text=True,
                        errors="replace",
                        timeout=max(1.0, float(solver_timeout)),
                        cwd=str(workspace) if workspace else None,
                        env=env,
                        check=False,
                    )
                except subprocess.TimeoutExpired as exc:
                    raise ServiceError(f"stage {stage} solver timed out") from exc
                answer = _find_answer(proc.stdout)
                if not answer:
                    answer = _find_answer(proc.stderr)
                if not answer:
                    raise ServiceError(f"stage {stage} solver returned no answer")
                if answer_format == "hex":
                    clean = answer.strip().lower()
                    if clean.startswith("0x"):
                        clean = clean[2:]
                    if len(clean) % 2 or not re.fullmatch(r"[0-9a-f]+", clean):
                        raise ServiceError(f"stage {stage} solver returned invalid hex")
                    wire = clean + "\n"
                elif answer_format == "base64":
                    import base64

                    wire = base64.b64decode(answer).decode("latin-1") + "\n"
                else:
                    wire = answer + "\n"
                try:
                    session.send(wire.encode())
                except ServiceError:
                    if not reconnect:
                        raise
                    session.connect()
                    session.send(wire.encode())
                duration_ms = int((time.monotonic() - started) * 1000)
                if challenge_id:
                    db.upsert_stage(
                        challenge_id,
                        stage,
                        campaign_id=state.id,
                        status="answered",
                        prompt=prompt,
                        fields=parsed,
                        answer=answer,
                        duration_ms=duration_ms,
                    )
                state.stages_done = stage
                state.transcript.append(
                    {"stage": stage, "event": "answer", "data": answer, "duration_ms": duration_ms}
                )

                patterns = [prompt_pattern, flag_regex or DEFAULT_FLAG_REGEX]
                try:
                    response_bytes, matched_name, matched_any = session.read_until_any(
                        patterns, timeout=per_stage_timeout
                    )
                except ServiceError:
                    if not reconnect:
                        raise
                    session.connect()
                    response_bytes, matched_name, matched_any = session.read_until_any(
                        patterns, timeout=per_stage_timeout
                    )
                response = response_bytes.decode("utf-8", "replace")
                state.transcript.append(
                    {"stage": stage, "event": "response", "data": response[-4000:]}
                )
                # Check both the just-read response and anything already
                # buffered after a next-stage prompt.  A final banner can
                # contain the flag after the last prompt.
                combined = response + session.buffer.decode("utf-8", "replace")
                found = [item["value"] for item in find_flags(combined, flag_regex=flag_regex or "")]
                if not found:
                    found = [match.group(0) for match in flag_pattern.finditer(combined)]
                if found:
                    state.flag = found[-1]
                    state.status = "done"
                    state.finished_at = time.time()
                    if challenge_id:
                        db.update_campaign(
                            state.id,
                            status="done",
                            stages_done=state.stages_done,
                            flag=state.flag,
                            transcript=state.transcript,
                        )
                    return
                if matched_name == prompt_pattern and matched_any:
                    next_prompt = response_bytes
                    continue
                if not matched_any:
                    raise ServiceError(f"stage {stage} produced no next prompt or flag")
                # Flag regex matched but find_flags did not accept it; keep going.
        except Exception as exc:
            state.status = "stopped" if state.stop_event.is_set() else "failed"
            state.error = f"{type(exc).__name__}: {exc}"
            state.finished_at = time.time()
            if challenge_id:
                db.update_campaign(
                    state.id,
                    status=state.status,
                    stages_done=state.stages_done,
                    error=state.error,
                    transcript=state.transcript,
                )
            raise
        else:
            if state.status == "running":
                state.status = "done"
                state.finished_at = time.time()
                if challenge_id:
                    db.update_campaign(
                        state.id,
                        status="done",
                        stages_done=state.stages_done,
                        flag=state.flag,
                        transcript=state.transcript,
                    )
        finally:
            if challenge_id and workspace is not None:
                evidence = workspace / "evidence"
                evidence.mkdir(parents=True, exist_ok=True)
                payload = {
                    "campaign_id": state.id,
                    "challenge_id": challenge_id,
                    "status": state.status,
                    "flag": state.flag,
                    "error": state.error,
                    "transcript": state.transcript,
                }
                (evidence / f"campaign_{state.id}.json").write_text(
                    json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
                )
            if owns_session:
                session.close()


_SHELL_INLINE_FLAGS = {"-c", "/c", "-command", "-encodedcommand", "--eval", "-eval"}


def allow_exec(name: str, argv: list[str] | None = None) -> bool:
    """Return True when ``name`` may be executed by the campaign solver.

    A shell is allowed to run a script file but not an inline string: the
    campaign solver already accepts arbitrary Python through ``solver_code``,
    so ``solver_command="sh -c ..."`` adds no capability while bypassing every
    argument check.
    """
    if os.path.sep in name:
        if not Path(name).is_file():
            return False
        resolved = name
    else:
        resolved = shutil_which(name) or ""
        if not resolved:
            return False
    base = Path(resolved).name.lower()
    if base in {"sh", "bash", "dash", "zsh", "ksh", "cmd", "powershell", "pwsh"}:
        tail = [str(item).lower() for item in (argv or [])[1:]]
        if any(item in _SHELL_INLINE_FLAGS for item in tail):
            return False
    return True


def shutil_which(name: str) -> str | None:
    import shutil

    return shutil.which(name)


_CAMPAIGN_MANAGER = CampaignManager()


def get_campaign_manager() -> CampaignManager:
    return _CAMPAIGN_MANAGER


def save_transcript(session: ServiceSession, directory: Path, name: str = "") -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / (name or f"service_{session.id}.json")
    path.write_text(
        json.dumps(
            {
                "session": session.info(),
                "transcript": session.transcript,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    return path


def transcript_digest(transcript: str) -> str:
    return hashlib.sha256(transcript.encode("utf-8", "replace")).hexdigest()
