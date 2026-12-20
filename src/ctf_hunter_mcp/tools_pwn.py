"""MCP tools for stateful pwn work, remote libc resolution, and FSOP.

These tools complement ``run_solver``: they keep sockets and heap/menu state
alive across calls, expose an in-process Python scratchpad, and resolve the
exact remote libc from memory instead of relying on local offsets.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import re
import shutil
import time
import traceback
from pathlib import Path
from typing import Any

from .app import mcp
from .config import Settings
from .flags import scan_text
from .pwn_ops import (
    ELFImage,
    PwnError,
    PwnSession,
    chunked_reader,
    decompile_binary,
    find_libc_base,
    fsop_payload,
    libc_info,
    matrix_status,
    normalize_target,
    parse_target,
    pwn_py_namespace,
    resolve_remote_libc,
    session_manager,
    struct_offsets,
    toolchain_status,
    triage_binary,
)
from .runtime import get_runtime
from .solver import SolverRunner
from .verification import verify
from .workspace import relative_attachment_path, resolve_attachment, safe_extract


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(runtime: Any, challenge_id: str) -> dict:
    challenge = runtime.db.get_challenge(challenge_id) if challenge_id else None
    if not challenge:
        raise ValueError(f"challenge not found: {challenge_id}")
    return challenge


def _session(session_id: str) -> PwnSession:
    return session_manager().get(session_id)


def _as_int(value: Any, name: str = "value") -> int:
    if isinstance(value, int):
        return value
    text = str(value or "").strip().replace("_", "")
    try:
        return int(text, 0)
    except ValueError as exc:
        raise PwnError(f"{name} must be an integer: {value!r}") from exc


def _decode_payload(data: str, encoding: str) -> bytes:
    encoding = (encoding or "utf-8").strip().lower()
    if encoding in {"hex", "hexbytes"}:
        cleaned = re.sub(r"[\s:,_-]+", "", data or "")
        return bytes.fromhex(cleaned)
    if encoding in {"base64", "b64"}:
        import base64

        return base64.b64decode(data or "")
    if encoding in {"latin-1", "latin1", "binary"}:
        return (data or "").encode("latin-1")
    return (data or "").encode("utf-8")


def _payload_view(data: bytes) -> dict[str, Any]:
    return {
        "length": len(data),
        "text": data.decode("latin-1", "replace"),
        "hex": data.hex(),
    }


def _save_session_evidence(runtime: Any, session: PwnSession) -> dict[str, Any]:
    text = session.transcript_text()
    if not text:
        return {"ok": False, "error": "empty transcript"}
    if not session.challenge_id:
        return {"ok": False, "error": "session has no challenge_id"}
    challenge = runtime.db.get_challenge(session.challenge_id)
    if not challenge:
        return {"ok": False, "error": "challenge not found"}
    evidence_dir = Path(challenge["workspace"]) / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    path = evidence_dir / f"pwn-{session.id}.log"
    path.write_text(text, encoding="latin-1", errors="replace")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    runtime.db.add_finding(
        session.challenge_id,
        kind="pwn_session",
        value=session.id,
        source=f"pwn:{session.id}",
        confidence=0.85,
        metadata={
            "transcript": str(path),
            "sha256": digest,
            "host": session.host,
            "port": session.port,
            "tls": session.tls,
            "sent_bytes": session.sent_bytes,
            "received_bytes": session.received_bytes,
            "candidates": sorted(session.candidates),
        },
    )
    return {"ok": True, "path": str(path), "sha256": digest, "bytes": len(path.read_bytes())}


def _scan_and_verify(runtime: Any, session: PwnSession, text: str) -> list[dict[str, Any]]:
    if not session.challenge_id or not text:
        return []
    challenge = runtime.db.get_challenge(session.challenge_id)
    if not challenge:
        return []
    found = scan_text(
        text,
        flag_regex=challenge.get("flag_regex", ""),
        source=f"pwn:{session.id}",
    )
    results: list[dict[str, Any]] = []
    for item in found:
        value = str(item.get("value") or "").strip()
        if not value or value in session.candidates:
            continue
        session.candidates.add(value)
        runtime.db.add_finding(
            session.challenge_id,
            kind="flag_candidate",
            value=value,
            source=f"pwn:{session.id}",
            confidence=float(item.get("confidence", 0.8)),
            metadata={
                "session_id": session.id,
                "transcript": str(session.log_path or ""),
                "offset": item.get("offset"),
                "method": item.get("method", "regex"),
            },
        )
        try:
            results.append(
                verify(
                    runtime.db,
                    runtime.settings,
                    challenge,
                    value,
                    source=f"pwn:{session.id}",
                    method="pwn_session",
                )
            )
        except Exception:
            results.append({"candidate": value, "status": "candidate"})
    return results


# ================================================================ sessions
@mcp.tool()
def pwn_open(
    target: str,
    name: str = "",
    challenge_id: str = "",
    timeout: float = 10.0,
    tls: bool | None = None,
) -> dict[str, Any]:
    """Open a persistent TCP/TLS pwn session that survives across tool calls.

    Args:
        target: host:port, tcp://host:port, ssl://host:port, or an http(s) URL.
        name: Optional label.
        challenge_id: Optional challenge id; enables transcript evidence and
            automatic flag-candidate extraction.
        timeout: Socket timeout in seconds.
        tls: Force TLS on/off; inferred from the scheme when omitted.

    Use `pwn_send`, `pwn_recv_until`, `pwn_recv_exact`, `pwn_py`, and
    `pwn_close` afterwards. The session lives in the MCP server process.
    """
    try:
        runtime = get_runtime()
        parsed = parse_target(target)
        if tls is not None:
            parsed["tls"] = bool(tls)
            parsed["normalized"] = f"{'ssl' if tls else 'tcp'}://{parsed['host']}:{parsed['port']}"
        if challenge_id:
            challenge = _challenge(runtime, challenge_id)
            log_dir = Path(challenge["workspace"]) / "pwn"
        else:
            log_dir = runtime.settings.data_dir / "pwn"
        log_dir.mkdir(parents=True, exist_ok=True)
        # Reserve a log path before connecting so early bytes are captured.
        provisional = f"pending_{int(time.time())}_{os.getpid()}"
        log_path = log_dir / f"{provisional}.log"
        session = session_manager().open(
            name=name or parsed["normalized"],
            host=parsed["host"],
            port=parsed["port"],
            tls=parsed["tls"],
            timeout=max(0.1, float(timeout)),
            challenge_id=challenge_id,
            log_path=log_path,
        )
        # Rename the log to the real session id.
        real_log = log_dir / f"{session.id}.log"
        try:
            if log_path.exists():
                log_path.rename(real_log)
            session.log_path = real_log
        except OSError:
            pass
        return {
            "ok": True,
            "session": session.info(),
            "target": parsed["normalized"],
            "next": "pwn_recv_until(marker) or pwn_py(code)",
        }
    except Exception as exc:
        return _error("pwn_open_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_sessions() -> dict[str, Any]:
    """List live pwn sessions with byte counts and unread buffer sizes."""
    return {"ok": True, "count": len(session_manager().list()), "sessions": session_manager().list()}


@mcp.tool()
def pwn_send(
    session_id: str,
    data: str,
    encoding: str = "utf-8",
    newline: bool = False,
) -> dict[str, Any]:
    """Send text, hex, or base64 bytes to a persistent pwn session."""
    try:
        session = _session(session_id)
        payload = _decode_payload(data, encoding)
        if newline:
            sent = session.sendline(payload)
        else:
            sent = session.send(payload)
        return {"ok": True, "session_id": session_id, "sent": sent, "payload": _payload_view(payload)}
    except Exception as exc:
        return _error("pwn_send_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_recv(
    session_id: str,
    n: int = 4096,
    timeout: float = 5.0,
) -> dict[str, Any]:
    """Receive up to n bytes; returns text and hex. Does not block past timeout."""
    try:
        session = _session(session_id)
        try:
            data = session.recv(n, timeout=timeout)
        except TimeoutError:
            return {"ok": True, "session_id": session_id, "timeout": True, **_payload_view(b"")}
        runtime = get_runtime()
        verifications = _scan_and_verify(runtime, session, data.decode("latin-1", "replace"))
        return {
            "ok": True,
            "session_id": session_id,
            "timeout": False,
            "verifications": verifications,
            **_payload_view(data),
        }
    except Exception as exc:
        return _error("pwn_recv_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_recv_exact(
    session_id: str,
    n: int,
    timeout: float = 5.0,
) -> dict[str, Any]:
    """Receive exactly n bytes or fail after timeout."""
    try:
        session = _session(session_id)
        data = session.recv_exact(n, timeout=timeout)
        runtime = get_runtime()
        verifications = _scan_and_verify(runtime, session, data.decode("latin-1", "replace"))
        return {"ok": True, "session_id": session_id, "verifications": verifications, **_payload_view(data)}
    except Exception as exc:
        return _error("pwn_recv_exact_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_recv_until(
    session_id: str,
    marker: str,
    timeout: float = 5.0,
    encoding: str = "utf-8",
) -> dict[str, Any]:
    """Receive through a marker (inclusive). Marker can be utf-8 or hex."""
    try:
        session = _session(session_id)
        marker_bytes = _decode_payload(marker, encoding)
        data = session.recv_until(marker_bytes, timeout=timeout)
        runtime = get_runtime()
        verifications = _scan_and_verify(runtime, session, data.decode("latin-1", "replace"))
        return {"ok": True, "session_id": session_id, "verifications": verifications, **_payload_view(data)}
    except Exception as exc:
        return _error("pwn_recv_until_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_recv_all(session_id: str, timeout: float = 0.5) -> dict[str, Any]:
    """Drain everything currently buffered on the socket."""
    try:
        session = _session(session_id)
        data = session.recv_all(timeout=timeout)
        runtime = get_runtime()
        verifications = _scan_and_verify(runtime, session, data.decode("latin-1", "replace"))
        return {"ok": True, "session_id": session_id, "verifications": verifications, **_payload_view(data)}
    except Exception as exc:
        return _error("pwn_recv_all_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_transcript(session_id: str, limit: int = 20000) -> dict[str, Any]:
    """Return the latest transcript bytes for a session (text and hex tail)."""
    try:
        session = _session(session_id)
        text = session.transcript_text(limit=max(1000, int(limit)))
        return {
            "ok": True,
            "session_id": session_id,
            "session": session.info(),
            "transcript": text,
            "transcript_hex_tail": text.encode("latin-1", "replace")[-512:].hex(),
        }
    except Exception as exc:
        return _error("pwn_transcript_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_evidence(session_id: str) -> dict[str, Any]:
    """Write a session transcript into the challenge evidence folder and index it."""
    try:
        runtime = get_runtime()
        session = _session(session_id)
        result = _save_session_evidence(runtime, session)
        return {"ok": bool(result.get("ok")), "session_id": session_id, **result}
    except Exception as exc:
        return _error("pwn_evidence_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_close(session_id: str, save_evidence: bool = True) -> dict[str, Any]:
    """Close a pwn session, optionally saving its transcript as evidence."""
    try:
        runtime = get_runtime()
        session = _session(session_id)
        evidence = _save_session_evidence(runtime, session) if save_evidence and session.challenge_id else None
        session_manager().close(session_id)
        return {"ok": True, "session_id": session_id, "session": session.info(), "evidence": evidence}
    except Exception as exc:
        return _error("pwn_close_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_py(session_id: str, code: str, timeout: float = 30.0) -> dict[str, Any]:
    """Execute trusted Python against a live pwn session.

    The namespace contains ``s``/``session`` (send, recv, recv_until,
    recv_exact, recv_all), p64/u64/p32/u32/flat, safe_link, find_libc_base,
    resolve_libc, ELFImage, struct_offsets and fsop_payload. Set ``result`` to
    return a JSON-serializable value. Code runs in the MCP server process; use
    it only for authorized challenge work, not untrusted third-party code.
    """
    try:
        session = _session(session_id)
        namespace = pwn_py_namespace(session)
        stdout, stderr = io.StringIO(), io.StringIO()
        state: dict[str, Any] = {"error": None, "timed_out": False}

        def runner() -> None:
            try:
                compiled = compile(code or "", "<pwn_py>", "exec")
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    exec(compiled, namespace, namespace)
            except BaseException as exc:  # noqa: BLE001 - report to caller
                state["error"] = f"{type(exc).__name__}: {exc}"
                traceback.print_exc(file=stderr)

        import threading

        thread = threading.Thread(target=runner, daemon=True)
        thread.start()
        thread.join(max(0.1, float(timeout)))
        state["timed_out"] = thread.is_alive()
        result = namespace.get("result")
        if isinstance(result, (bytes, bytearray)):
            result = {"hex": bytes(result).hex(), "length": len(result)}
        elif result is not None:
            try:
                json.dumps(result)
            except TypeError:
                result = repr(result)
        output_text = stdout.getvalue()
        runtime = get_runtime()
        verifications = _scan_and_verify(runtime, session, output_text)
        return {
            "ok": state["error"] is None and not state["timed_out"],
            "session_id": session_id,
            "timed_out": state["timed_out"],
            "stdout": output_text[-50_000:],
            "stderr": stderr.getvalue()[-20_000:],
            "result": result,
            "error": state["error"],
            "verifications": verifications,
        }
    except Exception as exc:
        return _error("pwn_py_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ libc / ELF
@mcp.tool()
def pwn_libc_resolve(
    session_id: str,
    leak: str,
    read_code: str,
    names: list[str] | None = None,
    initial_span: int = 0x400000,
) -> dict[str, Any]:
    """Resolve the exact remote libc from an arbitrary-read primitive.

    ``read_code`` must define ``read(addr, n) -> bytes`` using the injected
    ``s`` session. Example:

        def read(addr, n):
            s.send(b"read " + hex(addr).encode() + b" " + str(n).encode() + b"\\n")
            s.recv_until(b"> ")
            return bytes.fromhex(s.recv_exact(n * 2).decode())

    The tool finds the base by page-mapping binary search, parses the in-memory
    ELF, and resolves system/_IO_* symbols for that build.
    """
    try:
        session = _session(session_id)
        namespace = pwn_py_namespace(session)
        exec(compile(read_code or "", "<libc_read>", "exec"), namespace, namespace)
        read = namespace.get("read")
        if not callable(read):
            return _error(
                "libc_read_missing",
                "read_code did not define a callable read(addr, n)",
                "Define read(addr, n) using s.send/s.recv_until/s.recv_exact.",
            )
        leak_value = _as_int(leak, "leak")
        result = resolve_remote_libc(
            read,
            leak_value,
            names=names or None,
            initial_span=max(0x1000, int(initial_span)),
        )
        return {"ok": bool(result.get("symbols")), "session_id": session_id, **result}
    except Exception as exc:
        return _error("libc_resolve_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_libc_info(path: str, names: list[str] | None = None) -> dict[str, Any]:
    """Parse a local libc/ELF file and return symbols, build id, version, offsets."""
    try:
        result = libc_info(path, names=names)
        return {"ok": True, **result}
    except Exception as exc:
        return _error("libc_info_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_struct_offsets(struct: str = "") -> dict[str, Any]:
    """Return glibc x86-64 struct offsets for _IO_FILE/_IO_wide_data/_IO_jump_t."""
    try:
        return {"ok": True, "structs": struct_offsets(struct)}
    except Exception as exc:
        return _error("struct_offsets_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_fsop_payload(
    wfile_jumps: str,
    system: str,
    stdout: str = "0",
    fake_file: str = "0",
    wide_data: str = "0",
    vtable: str = "0",
    lock: str = "0",
    command: str = "  sh",
    list_all: str = "0",
    chain: str = "0",
) -> dict[str, Any]:
    """Build a version-safe house-of-apple-2 FILE/wide_data/jump-table blob.

    Use ``stdout`` to overwrite _IO_2_1_stdout_ in place, or ``fake_file`` plus
    ``list_all`` to point the exit list at a fake FILE in writable memory. The
    returned ``writes`` list is ready for an arbitrary write primitive.
    """
    try:
        result = fsop_payload(
            wfile_jumps=_as_int(wfile_jumps, "wfile_jumps"),
            system=_as_int(system, "system"),
            stdout=_as_int(stdout, "stdout"),
            fake_file=_as_int(fake_file, "fake_file"),
            wide_data=_as_int(wide_data, "wide_data"),
            vtable=_as_int(vtable, "vtable"),
            lock=_as_int(lock, "lock"),
            command=command,
            list_all=_as_int(list_all, "list_all"),
            chain=_as_int(chain, "chain"),
        )
        return result
    except Exception as exc:
        return _error("fsop_payload_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ triage
def _looks_executable(path: Path) -> bool:
    try:
        head = path.open("rb").read(4)
    except OSError:
        return False
    return head[:4] == b"\x7fELF" or head[:2] == b"MZ"


def _find_binary_in_workspace(workspace: Path) -> Path | None:
    for folder in (workspace / "attachments", workspace / "extracted"):
        if not folder.is_dir():
            continue
        for path in sorted(folder.rglob("*")):
            if path.is_file() and _looks_executable(path):
                return path
    return None


def _pick_binary(runtime: Any, challenge: dict, attachment: str) -> Path:
    workspace = Path(challenge["workspace"])
    if attachment:
        path = resolve_attachment(challenge, attachment)
        if _looks_executable(path):
            return path
        try:
            safe_extract(path, workspace / "extracted")
        except Exception:
            pass
        found = _find_binary_in_workspace(workspace)
        if found:
            return found
        return path
    found = _find_binary_in_workspace(workspace)
    if found:
        return found
    attachments = runtime.db.list_attachments(challenge["id"])
    for item in attachments:
        path = relative_attachment_path(workspace, item)
        if not path.is_file():
            continue
        try:
            safe_extract(path, workspace / "extracted")
        except Exception:
            continue
        found = _find_binary_in_workspace(workspace)
        if found:
            return found
    for item in attachments:
        path = relative_attachment_path(workspace, item)
        if path.is_file():
            return path
    raise PwnError("challenge has no file attachment to triage")


@mcp.tool()
def pwn_triage(challenge_id: str, attachment: str = "", timeout: float = 120.0) -> dict[str, Any]:
    """Run pwn-focused static triage: protections, menu strings, free sites, UAF hints.

    Saves ``analysis/triage.json`` and ``analysis/disasm.asm`` in the challenge
    workspace. Use ``attachment`` (relative path) to pick a specific binary.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        path = _pick_binary(runtime, challenge, attachment)
        output = Path(challenge["workspace"]) / "analysis"
        report = triage_binary(path, output)
        runtime.db.add_finding(
            challenge_id,
            kind="pwn_triage",
            value=path.name,
            source=f"pwn_triage:{path.name}",
            confidence=0.9,
            metadata={
                "report": report.get("report_path"),
                "protections": report.get("protections"),
                "uaf_hints": report.get("uaf_hints", [])[:10],
            },
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "binary": str(path),
            "protections": report.get("protections"),
            "file": report.get("file"),
            "checksec": report.get("checksec"),
            "function_count": len(report.get("functions", []))
            if isinstance(report.get("functions"), list)
            else 0,
            "menu_strings": report.get("menu_strings", [])[:40],
            "free_contexts": report.get("free_contexts", [])[:5],
            "uaf_hints": report.get("uaf_hints", []),
            "jump_tables": report.get("jump_tables", [])[:10],
            "report_path": report.get("report_path"),
            "disassembly_path": report.get("disassembly_path"),
            "next": "pwn_decompile or inspect the saved report",
        }
    except Exception as exc:
        return _error("pwn_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_decompile(
    challenge_id: str,
    attachment: str = "",
    function: str = "",
    output_name: str = "decompiled.c",
    timeout: float = 180.0,
    engine: str = "auto",
) -> dict[str, Any]:
    """Decompile a challenge binary with Ghidra headless, rizin, or objdump.

    ``function`` can be an address or name for a single function. ``engine``
    may be auto, ghidra, rizin, or objdump. Output is written under the
    challenge workspace's ``analysis`` directory.
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        path = _pick_binary(runtime, challenge, attachment)
        output = Path(challenge["workspace"]) / "analysis"
        result = decompile_binary(
            path, output, function=function, engine=engine, timeout=timeout
        )
        if output_name and result.get("path"):
            target = output / output_name
            try:
                shutil.copyfile(result["path"], target)
                result["path"] = str(target)
            except OSError:
                pass
        runtime.db.add_finding(
            challenge_id,
            kind="pwn_decompile",
            value=Path(result.get("path", "")).name,
            source=f"pwn_decompile:{path.name}",
            confidence=0.85,
            metadata={"engine": result.get("engine"), "path": result.get("path")},
        )
        return {"ok": True, "challenge_id": challenge_id, "binary": str(path), **result}
    except Exception as exc:
        return _error("pwn_decompile_failed", f"{type(exc).__name__}: {exc}")


# ================================================================ libc matrix
@mcp.tool()
def pwn_libc_matrix_status() -> dict[str, Any]:
    """List libc builds available for cross-version exploit testing."""
    try:
        runtime = get_runtime()
        result = matrix_status(runtime.settings.libc_matrix_dir)
        return result
    except Exception as exc:
        return _error("libc_matrix_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_libc_matrix(
    challenge_id: str,
    code: str,
    libc_dirs: list[str] | None = None,
    network: str = "none",
    timeout: float = 120.0,
) -> dict[str, Any]:
    """Run an exploit script against each libc build in the matrix.

    The script receives CTF_LIBC_DIR (/libc), CTF_LIBC_LD (loader basename),
    CTF_CHALLENGE (/challenge), and CTF_TARGET. It should launch the challenge
    with the mounted loader, e.g.:

        ld = os.path.join(os.environ["CTF_LIBC_DIR"], os.environ["CTF_LIBC_LD"])
        subprocess.run([ld, "--library-path", os.environ["CTF_LIBC_DIR"],
                        "/challenge/chal"], check=False)
    """
    try:
        runtime = get_runtime()
        challenge = _challenge(runtime, challenge_id)
        entries = []
        if libc_dirs:
            for item in libc_dirs:
                path = Path(item).expanduser()
                libc = next(iter(path.glob("libc.so.6")), None) or next(iter(path.glob("**/libc.so.6")), None)
                ld = next(iter(path.glob("ld-linux*.so*")), None) or next(iter(path.glob("**/ld-linux*.so*")), None)
                if libc and ld:
                    entries.append({"label": path.name, "dir": str(path), "libc": str(libc), "ld": str(ld)})
        else:
            entries = matrix_status(runtime.settings.libc_matrix_dir).get("entries", [])
        if not entries:
            return _error(
                "libc_matrix_empty",
                "No libc builds found.",
                "Run pwn_libc_fetch or place libc.so.6 + ld-linux in the matrix directory.",
            )
        runner = SolverRunner(runtime.settings)
        results = []
        for entry in entries:
            try:
                result = runner.run(
                    challenge,
                    code=code,
                    timeout_seconds=int(timeout),
                    network=network,
                    extra_mounts=[(entry["dir"], "/libc", True)],
                    environment={
                        "CTF_LIBC_DIR": "/libc",
                        "CTF_LIBC_LD": Path(entry["ld"]).name,
                        "CTF_CHALLENGE": "/challenge",
                        "CTF_TARGET": challenge.get("target", ""),
                        "CTF_LIBC_LABEL": entry.get("label", ""),
                    },
                )
                results.append(
                    {
                        "label": entry.get("label"),
                        "version": entry.get("version", ""),
                        "exit_code": result.get("exit_code"),
                        "timed_out": result.get("timed_out"),
                        "stdout": result.get("stdout", "")[-8000:],
                        "stderr": result.get("stderr", "")[-4000:],
                    }
                )
            except Exception as exc:  # noqa: BLE001 - report per-libc failure
                results.append({"label": entry.get("label"), "error": f"{type(exc).__name__}: {exc}"})
        return {"ok": True, "challenge_id": challenge_id, "count": len(results), "results": results}
    except Exception as exc:
        return _error("libc_matrix_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_libc_fetch(labels: list[str] | None = None, timeout: float = 600.0) -> dict[str, Any]:
    """Download common Ubuntu libc builds into the matrix directory.

    Uses ``scripts/fetch_libc_matrix.sh``. Labels are optional (for example
    ``["2.39", "2.42"]``); without labels the script fetches its default set.
    """
    try:
        runtime = get_runtime()
        script = Path(runtime.settings.workspace) / "scripts" / "fetch_libc_matrix.sh"
        if not script.is_file():
            return _error("libc_fetch_missing", f"missing script: {script}")
        cmd = ["bash", str(script), "--dest", str(runtime.settings.libc_matrix_dir)]
        for label in labels or []:
            cmd.extend(["--label", str(label)])
        from .pwn_ops import run_command

        result = run_command(cmd, timeout=timeout, max_output=2_000_000)
        status = matrix_status(runtime.settings.libc_matrix_dir)
        return {"ok": result["ok"], **result, "matrix": status}
    except Exception as exc:
        return _error("libc_fetch_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pwn_toolchain_status() -> dict[str, Any]:
    """Report pwn tooling (ncat, pwntools, rizin, gdb, checksec, patchelf, Ghidra)."""
    try:
        return toolchain_status()
    except Exception as exc:
        return _error("pwn_toolchain_failed", f"{type(exc).__name__}: {exc}")
