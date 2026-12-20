"""Persistent, warm Docker sandbox sessions.

The one-shot solver container is ideal for a single script.  Multi-stage or
interactive work needs a container that stays alive so compiled tools, venvs,
and downloaded artifacts survive across calls.  These helpers start a
long-lived container, exec commands in it, and copy files in/out.
"""

from __future__ import annotations

import json
import logging
import os
import re
import shutil
import subprocess
import threading
import time
import uuid
from pathlib import Path
from typing import Any

from .config import Settings
from .db import utc_now
from .solver import whisper_cache_mount

LOG = logging.getLogger(__name__)

NETWORK_MODES = {"none", "bridge", "host"}
_SAFE = re.compile(r"[^A-Za-z0-9._-]+")


class SandboxError(ValueError):
    pass


def _docker() -> str:
    docker = shutil.which("docker")
    if not docker:
        raise SandboxError("docker is not installed")
    return docker


def _run(cmd: list[str], timeout: float = 60.0) -> dict[str, Any]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
    except (OSError, subprocess.SubprocessError) as exc:
        raise SandboxError(f"docker command failed: {exc}") from exc
    return {
        "exit_code": proc.returncode,
        "stdout": proc.stdout or "",
        "stderr": proc.stderr or "",
    }


class SandboxManager:
    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._sessions: dict[str, dict[str, Any]] = {}

    def _state_path(self, settings: Settings) -> Path:
        return settings.data_dir / "sandbox_sessions.json"

    def _load(self, settings: Settings) -> None:
        path = self._state_path(settings)
        if not path.is_file():
            return
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return
        if isinstance(data, dict):
            self._sessions.update(data)

    def _save(self, settings: Settings) -> None:
        path = self._state_path(settings)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._sessions, indent=2), encoding="utf-8")
        tmp.replace(path)

    def start(
        self,
        settings: Settings,
        challenge: dict | None,
        *,
        image: str = "",
        network: str = "none",
        memory_mb: int = 0,
        cpus: float = 0.0,
        timeout: float = 60.0,
        env: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        docker = _docker()
        image = image or settings.solver_image
        network = (network or "none").lower()
        if network not in NETWORK_MODES:
            raise SandboxError("network must be one of: none, bridge, host")
        memory = int(memory_mb or settings.solver_memory_mb)
        cpu = float(cpus or settings.solver_cpus)
        session_id = f"sbx_{uuid.uuid4().hex[:10]}"
        container = f"ctf-sbx-{uuid.uuid4().hex[:10]}"
        if challenge is not None:
            base = Path(challenge["workspace"]) / "sandbox" / session_id
        else:
            base = settings.data_dir / "sandboxes" / session_id
        work = base / "work"
        work.mkdir(parents=True, exist_ok=True)
        os.chmod(work, 0o777)
        command = [
            docker, "run", "-d", "--name", container,
            "--network", network,
            "--memory", f"{memory}m",
            "--cpus", str(cpu),
            "--pids-limit", str(settings.solver_pids_limit),
            "--read-only",
            "--tmpfs", "/tmp:rw,exec,nosuid,size=256m",
            "--security-opt", "no-new-privileges",
            "--cap-drop", "ALL",
            "-e", "HOME=/tmp",
            "-e", "PYTHONUNBUFFERED=1",
        ]
        command.extend(whisper_cache_mount(settings))
        command.extend([
            "-v", f"{work}:/work:rw",
            "-w", "/work",
        ])
        if challenge is not None:
            command.extend(["-v", f"{Path(challenge['workspace']).resolve()}:/challenge:ro"])
        for key, value in (env or {}).items():
            command.extend(["-e", f"{key}={value}"])
        command.extend([image, "tail", "-f", "/dev/null"])
        result = _run(command, timeout=timeout)
        if result["exit_code"] != 0:
            raise SandboxError(result["stderr"].strip() or "docker run failed")
        with self._lock:
            self._load(settings)
            self._sessions[session_id] = {
                "session_id": session_id,
                "container": container,
                "image": image,
                "network": network,
                "work_dir": str(work),
                "challenge_id": (challenge or {}).get("id", ""),
                "created_at": utc_now(),
                "status": "running",
            }
            self._save(settings)
        return dict(self._sessions[session_id])

    def _load_session(self, settings: Settings, session_id: str) -> dict[str, Any]:
        with self._lock:
            self._load(settings)
            session = self._sessions.get(session_id)
        if session is None:
            raise SandboxError(f"unknown sandbox session: {session_id}")
        return session

    def exec(
        self,
        settings: Settings,
        session_id: str,
        command: str,
        *,
        timeout: float = 120.0,
        workdir: str = "/work",
    ) -> dict[str, Any]:
        session = self._load_session(settings, session_id)
        docker = _docker()
        started = time.monotonic()
        result = _run(
            [
                docker, "exec", "-i", "-w", workdir,
                session["container"], "bash", "-lc", command,
            ],
            timeout=timeout,
        )
        cap = settings.max_output_chars
        return {
            "ok": result["exit_code"] == 0,
            "session_id": session_id,
            "exit_code": result["exit_code"],
            "duration_ms": int((time.monotonic() - started) * 1000),
            "stdout": result["stdout"][:cap],
            "stderr": result["stderr"][:cap],
            "truncated": len(result["stdout"]) > cap or len(result["stderr"]) > cap,
        }

    def put(
        self,
        settings: Settings,
        session_id: str,
        local_path: str,
        container_path: str = "/work/",
    ) -> dict[str, Any]:
        session = self._load_session(settings, session_id)
        local = Path(local_path).expanduser().resolve()
        if not local.is_file():
            raise SandboxError(f"local file not found: {local}")
        docker = _docker()
        result = _run(
            [docker, "cp", str(local), f"{session['container']}:{container_path}"],
            timeout=120,
        )
        return {
            "ok": result["exit_code"] == 0,
            "local": str(local),
            "container": f"{session['container']}:{container_path}",
            "stderr": result["stderr"][-2000:],
        }

    def get(
        self,
        settings: Settings,
        session_id: str,
        container_path: str,
        local_path: str = "",
    ) -> dict[str, Any]:
        session = self._load_session(settings, session_id)
        docker = _docker()
        if local_path:
            local = Path(local_path).expanduser().resolve()
        else:
            local = Path(session["work_dir"]) / Path(container_path).name
        local.parent.mkdir(parents=True, exist_ok=True)
        result = _run(
            [docker, "cp", f"{session['container']}:{container_path}", str(local)],
            timeout=120,
        )
        return {
            "ok": result["exit_code"] == 0,
            "container": container_path,
            "local": str(local),
            "stderr": result["stderr"][-2000:],
        }

    def stop(self, settings: Settings, session_id: str) -> dict[str, Any]:
        with self._lock:
            self._load(settings)
            session = self._sessions.pop(session_id, None)
            if session is not None:
                self._save(settings)
        if session is None:
            return {"ok": False, "error": "unknown session"}
        docker = _docker()
        result = _run([docker, "rm", "-f", session["container"]], timeout=60)
        return {
            "ok": result["exit_code"] == 0,
            "session_id": session_id,
            "stderr": result["stderr"][-2000:],
        }

    def list(self, settings: Settings) -> list[dict[str, Any]]:
        with self._lock:
            self._load(settings)
            items = [dict(value) for value in self._sessions.values()]
        docker = shutil.which("docker")
        if docker:
            for item in items:
                result = _run(
                    [docker, "inspect", "-f", "{{.State.Running}}", item["container"]],
                    timeout=10,
                )
                item["running"] = result["stdout"].strip() == "true"
                if not item["running"]:
                    item["status"] = "stopped"
        return items


_SANDBOX_MANAGER = SandboxManager()


def get_sandbox_manager() -> SandboxManager:
    return _SANDBOX_MANAGER
