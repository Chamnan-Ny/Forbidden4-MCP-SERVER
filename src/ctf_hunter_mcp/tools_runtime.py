"""Stateful runtime tools: service campaigns, binary instrumentation, sandboxes.

These complement the offline artifact techniques in ``tools.py``.  They are
registered by importing this module from ``server.py``.
"""

from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
import shlex
import urllib.parse
from pathlib import Path
from typing import Any

from . import binary_tools
from . import provenance as provenance_module
from .app import mcp
from .arx import trace_from_hex
from .db import Database
from .classifier import classify
from .flags import find_flags, strings_from_bytes
from .playbooks import PlaybookStore, redact_flags
from .runtime import get_runtime
from .sandbox import SandboxError, get_sandbox_manager
from .solver import SolverError, resolve_solver_image
from .service import (
    DEFAULT_FIELDS,
    DEFAULT_PROMPT_REGEX,
    CampaignManager,
    ServiceError,
    get_campaign_manager,
    get_service_manager,
    save_transcript,
)
from .verification import extract_service_acceptance, verify

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(db: Database, challenge_id: str) -> dict:
    record = db.get_challenge(challenge_id) if challenge_id else None
    if challenge_id and not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record or {}


def _parse_target(target: str) -> tuple[str, int, bool, str]:
    raw = (target or "").strip()
    if not raw:
        raise ValueError("target is empty")
    tls = True
    if "://" in raw:
        parsed = urllib.parse.urlparse(raw)
        scheme = (parsed.scheme or "").lower()
        if scheme in ("http", "https", "tcp", "ssl", "tls"):
            tls = scheme in ("https", "ssl", "tls")
        host = parsed.hostname or ""
        default = 443 if scheme == "https" else 80 if scheme == "http" else 0
        port = parsed.port or default
        return host, int(port), tls, raw
    if raw.lower().startswith("ssl://") or raw.lower().startswith("tls://"):
        raw = raw.split("://", 1)[1]
        tls = True
    if raw.count(":") == 1:
        host, port_text = raw.rsplit(":", 1)
        return host, int(port_text), tls, raw
    return raw, 0, tls, raw


@mcp.tool()
def service_session_start(
    host: str = "",
    port: int = 0,
    tls: bool = True,
    timeout: float = 10.0,
    server_hostname: str = "",
    verify_tls: bool = False,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Open a persistent TCP/TLS session and keep it alive across tool calls.

    Use this for service challenges that send a prompt, expect an answer, and
    advance to the next stage.  Pair it with ``service_session_read`` /
    ``service_session_send``, or hand the ``session_id`` to
    ``campaign_solve`` for an automated multi-stage run.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if not host and challenge.get("target"):
            host, parsed_port, parsed_tls, _ = _parse_target(challenge["target"])
            port = port or parsed_port
            if tls is True:
                tls = parsed_tls
        if not port:
            return _error("missing_port", "port is required (or set it in the challenge target)")
        session = get_service_manager().open(
            host,
            port,
            tls=tls,
            timeout=timeout,
            server_hostname=server_hostname,
            verify_tls=verify_tls,
            challenge_id=challenge_id,
        )
        return {"ok": True, "session": session.info()}
    except Exception as exc:
        LOG.exception("service_session_start failed")
        return _error("service_start_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def service_session_read(
    session_id: str,
    until: str = "",
    timeout: float = 10.0,
    max_bytes: int = 1_000_000,
) -> dict[str, Any]:
    """Read from a persistent service session.

    ``until`` is an optional regex (escape literal '?' as ``\\?``).  With no
    pattern, returns whatever is currently available.  Bytes after the match
    stay buffered for the next read.  The full transcript is retained.
    """
    try:
        session = get_service_manager().get(session_id)
        data, matched = session.read_until(until, timeout=timeout, max_bytes=max_bytes)
        text = data.decode("utf-8", "replace")
        return {
            "ok": True,
            "session_id": session_id,
            "matched": matched,
            "bytes": len(data),
            "text": text,
            "hex": data.hex()[:40000],
            "connected": session.connected,
            "buffered_bytes": len(session.buffer),
        }
    except Exception as exc:
        LOG.exception("service_session_read failed")
        return _error("service_read_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def service_session_send(
    session_id: str,
    data: str,
    newline: bool = True,
    encoding: str = "text",
) -> dict[str, Any]:
    """Send data to a persistent service session (text, hex, or base64)."""
    try:
        session = get_service_manager().get(session_id)
        enc = (encoding or "text").lower()
        if enc == "hex":
            payload = bytes.fromhex(data.strip())
        elif enc == "base64":
            payload = base64.b64decode(data)
        else:
            payload = data.encode("utf-8", "replace")
        if newline and not payload.endswith(b"\n"):
            payload += b"\n"
        sent = session.send(payload)
        return {
            "ok": True,
            "session_id": session_id,
            "sent_bytes": sent,
            "preview": payload[:200].decode("utf-8", "replace"),
        }
    except Exception as exc:
        LOG.exception("service_session_send failed")
        return _error("service_send_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def service_session_close(session_id: str, save_transcript_to_challenge: bool = False) -> dict[str, Any]:
    """Close a persistent service session and optionally save its transcript."""
    runtime = get_runtime()
    try:
        session = get_service_manager().get(session_id)
        saved = ""
        if save_transcript_to_challenge and session.challenge_id:
            challenge = _challenge(runtime.db, session.challenge_id)
            path = save_transcript(
                session, Path(challenge["workspace"]) / "evidence", f"service_{session_id}.json"
            )
            saved = str(path)
        get_service_manager().close(session_id)
        return {"ok": True, "session_id": session_id, "transcript_path": saved,
                "transcript_events": len(session.transcript)}
    except Exception as exc:
        LOG.exception("service_session_close failed")
        return _error("service_close_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def service_session_list() -> dict[str, Any]:
    """List live persistent service sessions."""
    return {"ok": True, "sessions": get_service_manager().list()}


@mcp.tool()
def campaign_solve(
    challenge_id: str = "",
    session_id: str = "",
    host: str = "",
    port: int = 0,
    tls: bool = True,
    server_hostname: str = "",
    verify_tls: bool = False,
    prompt_regex: str = DEFAULT_PROMPT_REGEX,
    fields: dict[str, str] | None = None,
    solver_code: str = "",
    solver_path: str = "",
    solver_command: str = "",
    solver_timeout: float = 30.0,
    answer_format: str = "hex",
    max_stages: int = 0,
    per_stage_timeout: float = 10.0,
    overall_timeout: float = 300.0,
    flag_regex: str = "",
    allow_execution: bool = False,
    reconnect: bool = True,
    dry_run: bool = False,
    background: bool = False,
) -> dict[str, Any]:
    """Solve a live multi-stage service in one loop.

    The tool reads until ``prompt_regex``, extracts fields with the supplied
    regexes, runs the per-stage solver with a JSON payload on stdin, sends the
    answer, and repeats until a flag appears or the connection closes.

    Solver contract:
      stdin:  {"stage": 1, "prompt": "...", "fields": {"WRAP": "...", "TARGET": "..."}}
      stdout: the answer (hex by default), or JSON {"answer": "..."}.
    Fields are also exported as ``FIELD_WRAP``, ``FIELD_TARGET``, etc.

    ``allow_execution=true`` is required.  Set ``background=true`` for a
    long-running campaign and poll with ``campaign_status``.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        if not flag_regex:
            flag_regex = str(challenge.get("flag_regex") or "")
        if not session_id:
            if not host and challenge.get("target"):
                host, parsed_port, parsed_tls, _ = _parse_target(challenge["target"])
                port = port or parsed_port
                if tls is True:
                    tls = parsed_tls
            if not host:
                return _error("missing_target", "provide session_id or host/port (or a challenge target)")
        allowed = bool(allow_execution or runtime.settings.enable_execution)
        if not allowed and not dry_run:
            return _error(
                "execution_disabled",
                "allow_execution=true is required to run a campaign solver",
            )
        manager = get_campaign_manager()
        result = manager.start(
            db=runtime.db,
            challenge=challenge or None,
            host=host,
            port=port,
            tls=tls,
            server_hostname=server_hostname,
            verify_tls=verify_tls,
            session_id=session_id,
            prompt_regex=prompt_regex,
            fields=fields or dict(DEFAULT_FIELDS),
            solver_code=solver_code,
            solver_path=solver_path,
            solver_command=solver_command,
            solver_timeout=solver_timeout,
            answer_format=answer_format,
            max_stages=max_stages,
            per_stage_timeout=per_stage_timeout,
            overall_timeout=overall_timeout,
            flag_regex=flag_regex,
            allow_execution=allowed,
            reconnect=reconnect,
            dry_run=dry_run,
            background=background,
        )
        return result
    except Exception as exc:
        LOG.exception("campaign_solve failed")
        return _error("campaign_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def campaign_status(campaign_id: str = "", challenge_id: str = "") -> dict[str, Any]:
    """Return live campaign progress plus persisted stage/campaign rows.

    Passing only ``campaign_id`` is enough: the challenge is resolved from the
    stored campaign and its stage history is included.
    """
    runtime = get_runtime()
    try:
        manager = get_campaign_manager()
        runtime.db.recover_interrupted_campaigns(manager.active_ids())
        live = manager.list(challenge_id)
        selected = None
        if campaign_id:
            try:
                selected = manager.get(campaign_id).info()
            except ServiceError:
                selected = runtime.db.get_campaign(campaign_id)
                if selected:
                    # Persisted rows use ``id``; keep the live shape consistent.
                    selected.setdefault("campaign_id", selected.get("id"))
            if selected and not challenge_id:
                challenge_id = str(selected.get("challenge_id") or "")
        campaigns = runtime.db.list_campaigns(challenge_id) if challenge_id else []
        stages = runtime.db.list_stages(challenge_id) if challenge_id else []
        return {
            "ok": True,
            "campaign": selected,
            "live": live,
            "campaigns": campaigns,
            "stages": stages,
            "challenge_id": challenge_id,
        }
    except Exception as exc:
        LOG.exception("campaign_status failed")
        return _error("campaign_status_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def campaign_stop(campaign_id: str) -> dict[str, Any]:
    """Request a running campaign to stop.

    Works for a live campaign and for one persisted by an earlier process, in
    which case the stored record is marked ``stopped``.
    """
    runtime = get_runtime()
    try:
        return {
            "ok": True,
            "campaign": get_campaign_manager().stop(campaign_id, db=runtime.db),
        }
    except Exception as exc:
        return _error("campaign_stop_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def list_campaign_stages(
    challenge_id: str = "", campaign_id: str = "", limit: int = 200
) -> dict[str, Any]:
    """List persisted stages for a multi-stage challenge.

    Accepts either ``challenge_id`` or ``campaign_id``; a campaign id resolves
    its challenge and filters stages to that campaign.
    """
    runtime = get_runtime()
    try:
        if campaign_id and not challenge_id:
            campaign = runtime.db.get_campaign(campaign_id)
            if not campaign:
                return _error("not_found", f"campaign not found: {campaign_id}")
            challenge_id = str(campaign.get("challenge_id") or "")
        if not challenge_id:
            return _error("missing_challenge", "provide challenge_id or campaign_id")
        _challenge(runtime.db, challenge_id)
        stages = runtime.db.list_stages(challenge_id, campaign_id=campaign_id, limit=limit)
        campaigns = runtime.db.list_campaigns(challenge_id, limit=20)
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "campaign_id": campaign_id,
            "stages": stages,
            "campaigns": campaigns,
        }
    except Exception as exc:
        return _error("list_stages_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def local_oracle(
    challenge_id: str = "",
    binary: str = "",
    relative_path: str = "",
    args: list[str] | None = None,
    stdin: str = "",
    stdin_hex: str = "",
    env: dict[str, str] | None = None,
    timeout: float = 15.0,
    cwd: str = "",
    preload: str = "",
    hook: list[str] | None = None,
    allow_execution: bool = False,
) -> dict[str, Any]:
    """Run a local binary with controlled input/env and capture its output.

    Use ``hook=["memcmp"]`` to auto-generate an LD_PRELOAD hook and capture
    the compared buffers.  ``stdin_hex`` sends raw bytes.  This is the fast
    local oracle for reversing: no Docker cold start, no custom C harness.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        result = binary_tools.run_oracle(
            runtime.settings,
            challenge,
            binary=binary,
            relative_path=relative_path,
            args=args or [],
            stdin=stdin,
            stdin_hex=stdin_hex,
            env=env,
            timeout=timeout,
            cwd=cwd,
            preload=preload,
            hook=hook,
            allow_execution=allow_execution,
        )
        return {"ok": True, **result}
    except Exception as exc:
        LOG.exception("local_oracle failed")
        return _error("oracle_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def hook_libc(
    challenge_id: str = "",
    functions: list[str] | None = None,
    output_name: str = "hook.so",
) -> dict[str, Any]:
    """Generate and compile an LD_PRELOAD hook for memcmp/strcmp/strncmp/strcpy.

    Hook events are emitted as ``CTF_HOOK {json}`` lines on stderr and are
    parsed automatically by ``local_oracle``.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        result = binary_tools.generate_hook(
            runtime.settings,
            challenge,
            functions=functions or ["memcmp"],
            output_name=output_name,
        )
        return result
    except Exception as exc:
        LOG.exception("hook_libc failed")
        return _error("hook_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def debug_trace(
    challenge_id: str = "",
    binary: str = "",
    relative_path: str = "",
    breakpoints: list[dict[str, Any]] | None = None,
    gdb_script: str = "",
    pie_base: str = "",
    args: list[str] | None = None,
    stdin: str = "",
    stdin_hex: str = "",
    timeout: float = 20.0,
    allow_execution: bool = False,
) -> dict[str, Any]:
    """Run a scripted gdb trace and return the captured log.

    ``breakpoints`` is a list of ``{"spec": "*0x...", "commands": ["..."]}``
    entries.  ``pie_base="auto"`` resolves the PIE base before setting
    ``$base``.  Use ``gdb_script`` for full control.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        result = binary_tools.debug_trace(
            runtime.settings,
            challenge,
            binary=binary,
            relative_path=relative_path,
            breakpoints=breakpoints or [],
            gdb_script=gdb_script,
            pie_base=pie_base,
            args=args or [],
            stdin=stdin,
            stdin_hex=stdin_hex,
            timeout=timeout,
            allow_execution=allow_execution,
        )
        return {"ok": result.get("ok", False), **result}
    except Exception as exc:
        LOG.exception("debug_trace failed")
        return _error("trace_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def decompile_headless(
    challenge_id: str = "",
    binary: str = "",
    relative_path: str = "",
    functions: list[str] | None = None,
    addresses: list[str] | None = None,
    timeout: float = 180.0,
    engine: str = "auto",
) -> dict[str, Any]:
    """Decompile a binary without a GUI.

    Tries Ghidra headless first, then rizin disassembly, then objdump.  Pass
    function names or addresses to limit the output.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        result = binary_tools.decompile(
            runtime.settings,
            challenge,
            binary=binary,
            relative_path=relative_path,
            functions=functions or [],
            addresses=addresses or [],
            timeout=timeout,
            engine=engine,
        )
        return result
    except Exception as exc:
        LOG.exception("decompile_headless failed")
        return _error("decompile_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def vm_triage(
    challenge_id: str = "",
    binary: str = "",
    relative_path: str = "",
    max_functions: int = 120,
) -> dict[str, Any]:
    """Locate a custom VM's dispatch loop, handlers, and bytecode-like blobs.

    Returns dispatch candidates (indirect jumps / switch tables), long low-byte
    data regions, next actions, and an emulator skeleton.  This is the first
    step before decoding handlers and inverting the trace.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        return binary_tools.vm_triage(
            runtime.settings,
            challenge,
            binary=binary,
            relative_path=relative_path,
            max_functions=max_functions,
        )
    except Exception as exc:
        LOG.exception("vm_triage failed")
        return _error("vm_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def arx_invert(
    ops: list[dict[str, Any]],
    target_hex: str,
    width: int = 32,
) -> dict[str, Any]:
    """Invert a decoded ARX/VM instruction trace from a target state.

    Supported ops: add/sub/xor/rol/ror/mul/not/bswap/swap/add_reg/sub_reg/
    xor_reg/rol_reg/ror_reg/mix.  The forward trace is verified automatically.
    """
    try:
        return trace_from_hex(ops, target_hex, width=width)
    except Exception as exc:
        return _error("arx_invert_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_start(
    challenge_id: str = "",
    image: str = "",
    network: str = "none",
    memory_mb: int = 0,
    cpus: float = 0.0,
    timeout: float = 60.0,
    env: dict[str, str] | None = None,
    allow_execution: bool = False,
    profile: str = "",
) -> dict[str, Any]:
    """Start a persistent warm Docker sandbox (keeps compiled tools/state).

    Use ``profile`` (blockchain, mobile, audio, forensics, sage, full) to pick
    an optional solver profile image, or ``image`` for an explicit Docker image.
    """
    runtime = get_runtime()
    try:
        if not (allow_execution or runtime.settings.enable_execution):
            return _error("execution_disabled", "allow_execution=true is required")
        if profile:
            image = resolve_solver_image(runtime.settings.solver_image, profile)
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else None
        session = get_sandbox_manager().start(
            runtime.settings,
            challenge,
            image=image,
            network=network,
            memory_mb=memory_mb,
            cpus=cpus,
            timeout=timeout,
            env=env,
        )
        return {"ok": True, "session": session}
    except SolverError as exc:
        return _error("invalid_profile", str(exc))
    except Exception as exc:
        LOG.exception("sandbox_session_start failed")
        return _error("sandbox_start_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_exec(
    session_id: str,
    command: str,
    timeout: float = 120.0,
    workdir: str = "/work",
    allow_execution: bool = False,
) -> dict[str, Any]:
    """Execute a command in a persistent sandbox session."""
    runtime = get_runtime()
    try:
        if not (allow_execution or runtime.settings.enable_execution):
            return _error("execution_disabled", "allow_execution=true is required")
        return get_sandbox_manager().exec(
            runtime.settings, session_id, command, timeout=timeout, workdir=workdir
        )
    except Exception as exc:
        LOG.exception("sandbox_session_exec failed")
        return _error("sandbox_exec_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_put(
    session_id: str,
    local_path: str,
    container_path: str = "/work/",
) -> dict[str, Any]:
    """Copy a local file into a persistent sandbox session."""
    runtime = get_runtime()
    try:
        return get_sandbox_manager().put(
            runtime.settings, session_id, local_path, container_path
        )
    except Exception as exc:
        return _error("sandbox_put_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_get(
    session_id: str,
    container_path: str,
    local_path: str = "",
) -> dict[str, Any]:
    """Copy a file out of a persistent sandbox session."""
    runtime = get_runtime()
    try:
        return get_sandbox_manager().get(
            runtime.settings, session_id, container_path, local_path
        )
    except Exception as exc:
        return _error("sandbox_get_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_stop(session_id: str) -> dict[str, Any]:
    """Stop and remove a persistent sandbox session."""
    runtime = get_runtime()
    try:
        return get_sandbox_manager().stop(runtime.settings, session_id)
    except Exception as exc:
        return _error("sandbox_stop_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sandbox_session_list() -> dict[str, Any]:
    """List persistent sandbox sessions and whether their containers run."""
    runtime = get_runtime()
    try:
        return {"ok": True, "sessions": get_sandbox_manager().list(runtime.settings)}
    except Exception as exc:
        return _error("sandbox_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def challenge_fingerprint(
    challenge_id: str,
    max_strings: int = 300,
    limit: int = 5,
    search: bool = True,
) -> dict[str, Any]:
    """Build a feature query from the challenge artifacts and retrieve techniques.

    This is feature-based retrieval: binary/VM signals, notable strings, file
    kinds, and the classifier's category are combined into a query for the
    playbook/write-up store.  It also stores the fingerprint as a finding so a
    later run can compare the same challenge.
    """
    runtime = get_runtime()
    try:
        challenge = _challenge(runtime.db, challenge_id)
        terms: set[str] = set()
        files: list[dict[str, Any]] = []
        binaries_scanned = 0
        for attachment in runtime.db.list_attachments(challenge_id)[:20]:
            path = Path(attachment["stored_path"])
            if not path.is_absolute():
                path = Path(challenge["workspace"]) / path
            if not path.is_file():
                continue
            kind = str(attachment.get("kind") or "").lower()
            item: dict[str, Any] = {
                "name": attachment.get("name", path.name),
                "kind": kind,
                "size": path.stat().st_size,
                "sha256": attachment.get("sha256", ""),
            }
            files.append(item)
            if (
                kind in ("elf", "pe", "binary", "mach-o")
                and path.stat().st_size <= 32 * 1024 * 1024
                and binaries_scanned < 3
            ):
                binaries_scanned += 1
                try:
                    triage = binary_tools.vm_triage(
                        runtime.settings, challenge, binary=str(path), max_functions=60
                    )
                    item["vm"] = {
                        "suspected": triage.get("suspected_vm", False),
                        "dispatch": triage.get("dispatch_candidates", [])[:5],
                        "bytecode_candidates": len(triage.get("bytecode_candidates", [])),
                    }
                    if triage.get("suspected_vm"):
                        terms.update(
                            ["custom vm", "dispatch loop", "bytecode", "handler",
                             "invertible trace", "register machine"]
                        )
                except Exception:
                    item["vm"] = {"error": "triage_failed"}
                try:
                    with path.open("rb") as handle:
                        head = handle.read(8 * 1024 * 1024)
                    strings = strings_from_bytes(head, limit=max_strings)
                    item["strings_sample"] = strings[:30]
                    for text in strings:
                        lowered = text.lower()
                        for token in (
                            "vm", "dispatch", "opcode", "bytecode", "sbox", "aes", "rsa",
                            "xor", "nonce", "cipher", "encrypt", "decrypt", "flag", "menu",
                            "tls", "http", "sql", "jwt", "pcap", "lsb", "stego", "wallet",
                            "solidity", "evm", "shadow", "heap", "libc",
                        ):
                            if token in lowered:
                                terms.add(token)
                except OSError:
                    pass
            elif kind in ("pcap", "archive", "image", "audio"):
                terms.add(kind)
        description = str(challenge.get("description") or "")
        terms.update(
            token for token in re.findall(r"[A-Za-z][A-Za-z0-9_]{3,}", description.lower())[:20]
        )
        try:
            classification = runtime.db.latest_classification(challenge_id) or classify(
                description=description,
                hints=json.loads(challenge.get("hints_json") or "[]"),
                attachments=runtime.db.list_attachments(challenge_id),
                requested=challenge.get("category", "auto"),
            )
            item_category = str(classification.get("primary") or "")
            if item_category:
                terms.add(item_category)
            for secondary in classification.get("secondary", [])[:3]:
                terms.add(str(secondary))
        except Exception:
            item_category = str(challenge.get("category") or "")
        query = " ".join(sorted(term for term in terms if term)[:40])
        results: list[dict[str, Any]] = []
        if search and query:
            store = PlaybookStore(runtime.settings)
            docs = store.search_multi(
                query,
                category=item_category if item_category not in ("", "misc", "auto") else "",
                limit=max(1, min(20, limit)),
                include_related=True,
            )
            if not docs:
                docs = store.search(query, limit=max(1, min(20, limit)))
            for doc in docs:
                results.append(
                    {
                        "doc_id": doc.get("doc_id", ""),
                        "title": doc.get("title", ""),
                        "category": doc.get("category", ""),
                        "kind": doc.get("kind", ""),
                        "snippet": redact_flags(doc.get("body", ""))[:400],
                        "match_explanation": doc.get("match_explanation", ""),
                        "rrf_score": doc.get("rrf_score", 0.0),
                    }
                )
        runtime.db.add_finding(
            challenge_id,
            kind="challenge_fingerprint",
            value=query[:500],
            source="challenge_fingerprint",
            confidence=0.7,
            metadata={"files": files, "terms": sorted(terms)[:80], "results": len(results)},
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "query": query,
            "files": files,
            "terms": sorted(terms)[:80],
            "results": results,
            "next_actions": [
                "Use the top result as a technique hypothesis, not as proof.",
                "If a custom VM is suspected, run vm_triage/decompile_headless next.",
                "Record the outcome with record_attempt_feedback.",
            ],
        }
    except Exception as exc:
        LOG.exception("challenge_fingerprint failed")
        return _error("fingerprint_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def flag_provenance(
    challenge_id: str = "",
    candidate: str = "",
    binary: str = "",
    relative_path: str = "",
    target: str = "",
) -> dict[str, Any]:
    """Check whether a flag is reachable from the normal success path or is a decoy.

    A flag printed only from a ``getenv``/``ptrace``/debug branch, or printed
    before the program reads input, is marked as a decoy.  This is the check
    that prevents submitting a ``PINGAN_DEBUG``-style string.
    """
    runtime = get_runtime()
    try:
        value = (candidate or "").strip()
        if not value:
            return _error("missing_candidate", "candidate is required")
        challenge = _challenge(runtime.db, challenge_id) if challenge_id else {}
        if binary or relative_path:
            path = binary_tools.resolve_binary(
                runtime.settings,
                challenge or None,
                binary=binary,
                relative_path=relative_path,
            )
            result = provenance_module.evaluate_attachment(
                path, value, target=target or str(challenge.get("target") or "")
            )
            result["attachment"] = path.name
        else:
            if not challenge:
                return _error("missing_challenge", "challenge_id or binary is required")
            result = provenance_module.evaluate_attachments(runtime.db, challenge, value)
        if challenge:
            runtime.db.add_finding(
                challenge["id"],
                kind="flag_provenance",
                value=value,
                source=str(result.get("attachment") or "attachments"),
                confidence=float(result.get("score") or 0),
                metadata={
                    "level": result.get("level"),
                    "score": result.get("score"),
                    "reasons": result.get("reasons", []),
                    "signals": result.get("signals", {}),
                },
            )
        return {
            "ok": True,
            "candidate": value,
            "provenance": result,
            "summary": provenance_module.format_provenance(result),
        }
    except Exception as exc:
        LOG.exception("flag_provenance failed")
        return _error("provenance_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def verify_service_flag(
    challenge_id: str,
    candidate: str = "",
    transcript: str = "",
    source: str = "challenge_service",
    method: str = "campaign_solve",
    confirm: bool = False,
) -> dict[str, Any]:
    """Mark a flag verified when the challenge service printed it.

    ``transcript`` must contain the candidate (the raw service output).  If
    ``candidate`` is omitted, an embedded ``{"settled": true, "flag": ...}``
    acceptance object is extracted automatically.  This is an explicit,
    evidence-backed alternative to CTFd for instanced challenges.
    ``confirm=true`` is mandatory.
    """
    runtime = get_runtime()
    try:
        if not confirm:
            return _error("confirmation_required", "confirm=true is required")
        challenge = _challenge(runtime.db, challenge_id)
        value = (candidate or "").strip()
        text = transcript or ""
        if not text.strip():
            return _error("missing_transcript", "the raw service transcript is required")
        if not value:
            acceptance = extract_service_acceptance(text)
            if not acceptance:
                return _error(
                    "missing_candidate",
                    "candidate is required unless the transcript contains a settled/accepted object",
                )
            value = acceptance["candidate"]
        if value not in text:
            return _error("candidate_not_in_transcript", "candidate does not appear in the transcript")
        digest = hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()
        evidence = [
            {
                "type": "service_transcript",
                "source": source,
                "sha256": digest,
                "transcript": text[:8000],
            }
        ]
        result = verify(
            runtime.db,
            runtime.settings,
            challenge,
            value,
            source=source,
            method=method,
            platform="challenge_service",
            platform_status="settled",
            evidence=evidence,
        )
        return {
            "ok": True,
            "challenge_id": challenge_id,
            "service_verified": result.get("status") == "verified",
            "transcript_sha256": digest,
            **result,
        }
    except Exception as exc:
        LOG.exception("verify_service_flag failed")
        return _error("service_verify_failed", f"{type(exc).__name__}: {exc}")
