"""MCP tools for SQLite, USB HID, TLS keylogs, and LNK artifacts."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import forensics_more
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(challenge_id: str) -> dict[str, Any]:
    if not challenge_id:
        return {}
    record = get_runtime().db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _resolve(challenge_id: str, relative_path: str, file_path: str) -> Path:
    if relative_path:
        challenge = _challenge(challenge_id)
        if not challenge:
            raise ValueError("relative_path requires a challenge_id")
        return resolve_attachment(challenge, relative_path)
    if not file_path:
        raise ValueError("provide relative_path or file_path")
    candidate = Path(file_path).expanduser()
    if not candidate.is_absolute():
        challenge = _challenge(challenge_id)
        if challenge:
            return resolve_attachment(challenge, file_path)
        candidate = Path.cwd() / candidate
    return validate_import_path(candidate, get_runtime().settings)


def _record(challenge_id: str, kind: str, value: str, metadata: dict[str, Any]) -> None:
    if not challenge_id or not value:
        return
    try:
        get_runtime().db.add_finding(
            challenge_id,
            kind=kind,
            value=value[:1000],
            source="forensics_more",
            confidence=0.85,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record forensic finding", exc_info=True)


@mcp.tool()
def sqlite_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    limit: int = 50,
) -> dict[str, Any]:
    """Inspect any SQLite database: tables, columns, row counts, previews, flags.

    Read-only. Use it for app databases, notes, chats, browser profiles, and
    mobile data. Encrypted SQLCipher databases fail with a clear error.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_more.sqlite_triage(path, limit=limit)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "sqlite_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("sqlite_triage failed")
        return _error("sqlite_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def usb_hid_decode(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    timeout: float = 120.0,
) -> dict[str, Any]:
    """Decode USB HID keyboard traffic from a pcap into typed text.

    Extracts ``usbhid.data``/``usb.capdata`` reports, maps HID usage IDs, and
    handles shift. Use it for USB keyboard exfiltration pcaps.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_more.usb_hid_decode(path, timeout=timeout)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "usb_hid_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("usb_hid_decode failed")
        return _error("usb_hid_decode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def pcap_tls_decrypt(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    keylog_relative_path: str = "",
    keylog_path: str = "",
    output_dir: str = "",
    timeout: float = 180.0,
) -> dict[str, Any]:
    """Decrypt TLS traffic in a pcap with an SSLKEYLOGFILE.

    Returns HTTP requests and exports HTTP objects into the output directory.
    Use a keylog recovered from a browser profile, memory, or the challenge.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        keylog = _resolve(challenge_id, keylog_relative_path, keylog_path)
        if output_dir:
            target = Path(output_dir).expanduser()
        else:
            challenge = _challenge(challenge_id)
            base = Path(challenge["workspace"]) / "extracted" if challenge else path.parent
            target = base / f"tls_{path.stem}"
        result = forensics_more.pcap_tls_decrypt(path, keylog, target, timeout=timeout)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "tls_flag", result["flags"][0], {"pcap": str(path)})
        return result
    except Exception as exc:
        LOG.exception("pcap_tls_decrypt failed")
        return _error("pcap_tls_decrypt_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def lnk_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    limit: int = 200,
) -> dict[str, Any]:
    """Parse Windows .lnk shortcut files (single file or directory tree).

    Returns target, arguments, working directory, timestamps, volume/network
    metadata, and flags from the strings.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_more.lnk_triage(path, limit=limit)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "lnk_flag", result["flags"][0], {"path": str(path)})
        return result
    except Exception as exc:
        LOG.exception("lnk_triage failed")
        return _error("lnk_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def prefetch_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    limit: int = 200,
) -> dict[str, Any]:
    """Parse Windows Prefetch (.pf) files with libscca.

    Returns executable name, run count, last-run timestamps, referenced files,
    volume serials, and a prefetch hash. Accepts a single file or a directory.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_more.prefetch_triage(path, limit=limit)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "prefetch_flag", result["flags"][0], {"path": str(path)})
        return result
    except Exception as exc:
        LOG.exception("prefetch_triage failed")
        return _error("prefetch_triage_failed", f"{type(exc).__name__}: {exc}")
