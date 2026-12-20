"""MCP tools for hash and encrypted-file password cracking."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import cracking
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


def _resolve_file(challenge_id: str, relative_path: str, file_path: str) -> Path:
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


@mcp.tool()
def hash_crack(
    hashes: str,
    hash_type: str = "auto",
    wordlist: str = "",
    timeout: float = 120.0,
    rules: bool = True,
    incremental: bool = False,
    challenge_id: str = "",
) -> dict[str, Any]:
    """Crack password hashes with John the Ripper.

    ``hashes`` is one hash per line (or comma-separated). ``hash_type`` accepts
    a John format name (``raw-md5``, ``bcrypt``, ``netntlmv2``, ``zip``, ...);
    ``auto`` detects common prefixes and digest lengths. Uses rockyou when
    present, otherwise John's password list.
    """
    try:
        values = [item.strip() for line in hashes.splitlines() for item in line.split(",") if item.strip()]
        result = cracking.crack_hashes(
            values,
            hash_type=hash_type,
            wordlist=wordlist,
            timeout=timeout,
            rules=rules,
            incremental=incremental,
        )
        if challenge_id and result.get("cracked"):
            get_runtime().db.add_finding(
                challenge_id,
                kind="hash_crack",
                value="; ".join(f"{key[:16]}={value}" for key, value in result["cracked"].items())[:500],
                source="hash_crack",
                confidence=0.95,
                metadata={"format": result.get("format"), "count": result["cracked_count"]},
            )
        return {"ok": bool(result.get("cracked")), **result}
    except Exception as exc:
        LOG.exception("hash_crack failed")
        return _error("hash_crack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def crack_file(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    wordlist: str = "",
    timeout: float = 120.0,
    rules: bool = True,
    extract: bool = True,
    output_dir: str = "",
) -> dict[str, Any]:
    """Extract and crack a password-protected zip/rar/7z/pdf/office/KeePass file.

    Runs the matching ``*2john`` extractor, cracks the hash with John, and (for
    zip/7z/rar) extracts the archive into the challenge's ``extracted`` folder
    when ``extract`` is true.
    """
    try:
        path = _resolve_file(challenge_id, relative_path, file_path)
        challenge = _challenge(challenge_id)
        if output_dir:
            out = Path(output_dir).expanduser()
        elif challenge:
            out = Path(challenge["workspace"]) / "extracted" / f"cracked_{path.stem}"
        else:
            out = path.parent / f"cracked_{path.stem}"
        result = cracking.crack_file(
            path,
            wordlist=wordlist,
            timeout=timeout,
            rules=rules,
            extract=extract,
            output_dir=out,
        )
        result["file"] = str(path)
        if challenge_id and result.get("passwords"):
            get_runtime().db.add_finding(
                challenge_id,
                kind="file_password",
                value=str(result["passwords"][0])[:200],
                source="crack_file",
                confidence=0.95,
                metadata={
                    "file": str(path),
                    "format": result.get("format"),
                    "extracted_files": len((result.get("extraction") or {}).get("files", [])),
                },
            )
        return {"ok": bool(result.get("passwords")), **result}
    except Exception as exc:
        LOG.exception("crack_file failed")
        return _error("crack_file_failed", f"{type(exc).__name__}: {exc}")
