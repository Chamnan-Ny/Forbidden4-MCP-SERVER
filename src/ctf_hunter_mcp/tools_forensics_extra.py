"""MCP tools for disk images, EVTX logs, and registry hives."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import forensics_extra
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
            source="forensics_extra",
            confidence=0.8,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record forensic finding", exc_info=True)


@mcp.tool()
def disk_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    max_extract: int = 30,
    timeout: float = 180.0,
) -> dict[str, Any]:
    """Parse a disk image with SleuthKit and extract interesting text files.

    Runs ``mmls`` for partitions, ``fls`` for recursive listings, and ``icat``
    for small text/config files. Flags and previews are returned without
    modifying the image.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_extra.disk_triage(
            path,
            max_extract=max_extract,
            timeout=timeout,
        )
        flags = [flag for item in result.get("extracted", []) for flag in item.get("flags", [])]
        if challenge_id and flags:
            _record(challenge_id, "disk_flag", flags[0], {"image": str(path), "count": len(flags)})
        return result
    except Exception as exc:
        LOG.exception("disk_triage failed")
        return _error("disk_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def disk_extract(
    inode: str,
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    offset: int = 0,
    output_path: str = "",
    max_bytes: int = 2_000_000,
) -> dict[str, Any]:
    """Extract one inode from a disk image with ``icat``.

    ``offset`` is the partition start in sectors from ``disk_triage``. The file
    is written into the challenge workspace or ``output_path``.
    """
    try:
        import shutil
        import subprocess

        path = _resolve(challenge_id, relative_path, file_path)
        icat = shutil.which("icat")
        if not icat:
            raise ValueError("icat is not installed")
        command = [icat]
        if offset:
            command.extend(["-o", str(int(offset))])
        command.extend([str(path), str(inode)])
        proc = subprocess.run(command, capture_output=True, timeout=120, check=False)
        raw = proc.stdout or b""
        if not raw:
            return {"ok": False, "error": (proc.stderr or b"").decode("utf-8", errors="replace")[-1000:]}
        raw = raw[: max(1, min(int(max_bytes), 20_000_000))]
        if output_path:
            target = Path(output_path).expanduser()
        else:
            challenge = _challenge(challenge_id)
            base = Path(challenge["workspace"]) / "extracted" if challenge else path.parent
            base.mkdir(parents=True, exist_ok=True)
            target = base / f"inode_{inode}.bin"
        target.write_bytes(raw)
        text = raw.decode("utf-8", errors="replace")
        flags = list(dict.fromkeys(forensics_extra.FLAG_RE.findall(text)))
        return {
            "ok": True,
            "output": str(target),
            "bytes": len(raw),
            "flags": flags[:10],
            "preview": text[:2000],
        }
    except Exception as exc:
        LOG.exception("disk_extract failed")
        return _error("disk_extract_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def evtx_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    event_ids: list[int] | None = None,
    query: str = "",
    limit: int = 200,
    max_records: int = 200_000,
) -> dict[str, Any]:
    """Parse a Windows .evtx log with python-evtx.

    Filter by ``event_ids`` (for example 4624, 4688, 1102) or a free-text
    ``query``. Returns event-ID counts, matching records, and flag candidates.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_extra.evtx_triage(
            path,
            event_ids=event_ids,
            query=query,
            limit=limit,
            max_records=max_records,
        )
        if challenge_id and result.get("flags"):
            _record(challenge_id, "evtx_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("evtx_triage failed")
        return _error("evtx_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def registry_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    plugin: str = "",
    timeout: float = 180.0,
) -> dict[str, Any]:
    """Run RegRipper on a Windows registry hive and highlight useful lines.

    Leave ``plugin`` blank to run all hive-specific plugins; pass a plugin name
    (for example ``userassist``) for a focused run.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_extra.registry_triage(path, plugin=plugin, timeout=timeout)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "registry_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("registry_triage failed")
        return _error("registry_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def browser_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    limit: int = 200,
) -> dict[str, Any]:
    """Parse a Chromium/Firefox browser database (History, places.sqlite).

    Returns recent history, downloads, cookie metadata (not values), and flags.
    The file is opened read-only.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        result = forensics_extra.browser_triage(path, limit=limit)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "browser_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("browser_triage failed")
        return _error("browser_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def email_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
) -> dict[str, Any]:
    """Parse an .eml message: headers, body, URLs, attachments, and flags.

    Attachments are written to the challenge's ``extracted/email_*`` folder and
    hashed. Use this before a generic strings sweep on mail artifacts.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        if output_dir:
            target = Path(output_dir).expanduser()
        else:
            challenge = _challenge(challenge_id)
            base = Path(challenge["workspace"]) / "extracted" if challenge else path.parent
            target = base / f"email_{path.stem}"
        result = forensics_extra.email_triage(path, target)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "email_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("email_triage failed")
        return _error("email_triage_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def document_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    output_dir: str = "",
    timeout: float = 120.0,
) -> dict[str, Any]:
    """Triage a PDF or Office/ODF document.

    PDFs: metadata, extracted text, embedded attachments, image inventory, and
    JavaScript/URI markers. Office: XML text, macros, embedded objects, and
    external relationships. Flags and URLs are returned.
    """
    try:
        from . import document_triage

        path = _resolve(challenge_id, relative_path, file_path)
        if output_dir:
            target = Path(output_dir).expanduser()
        else:
            challenge = _challenge(challenge_id)
            base = Path(challenge["workspace"]) / "extracted" if challenge else path.parent
            target = base / f"document_{path.stem}"
        result = document_triage.document_triage(path, target, timeout=timeout)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "document_flag", result["flags"][0], {"file": str(path)})
        return result
    except Exception as exc:
        LOG.exception("document_triage failed")
        return _error("document_triage_failed", f"{type(exc).__name__}: {exc}")
