"""Additional pwn helpers."""

from __future__ import annotations

import logging
import re
import shutil
from pathlib import Path
from typing import Any

from . import forensics_more
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _resolve(challenge_id: str, relative_path: str, file_path: str) -> Path:
    if relative_path:
        challenge = get_runtime().db.get_challenge(challenge_id) if challenge_id else None
        if not challenge:
            raise ValueError("relative_path requires a challenge_id")
        return resolve_attachment(challenge, relative_path)
    if not file_path:
        raise ValueError("provide relative_path or file_path")
    candidate = Path(file_path).expanduser()
    if not candidate.is_absolute():
        candidate = Path.cwd() / candidate
    resolved = candidate.resolve()
    if resolved.is_file() and str(resolved).startswith(("/lib/", "/usr/lib/", "/usr/local/lib/")):
        return resolved
    return validate_import_path(candidate, get_runtime().settings)


@mcp.tool()
def one_gadget(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    level: int = 0,
    raw: bool = False,
    near: str = "",
    timeout: float = 120.0,
) -> dict[str, Any]:
    """Find one-gadget execve("/bin/sh") offsets in a libc.

    ``level`` 0-3 trades fewer constraints for more gadgets; ``raw`` returns
    offsets only; ``near`` orders gadgets by distance to a function or GOT entry.
    Use with a leaked libc base when a one-gadget satisfies the register state.
    """
    try:
        path = _resolve(challenge_id, relative_path, file_path)
        binary = shutil.which("one_gadget")
        if not binary:
            raise ValueError("one_gadget is not installed")
        command = [binary, str(path), "--level", str(max(0, min(int(level), 3)))]
        if raw:
            command.append("--raw")
        if near:
            command.extend(["--near", near])
        run = forensics_more._run(command, timeout)
        text = run["stdout"] + "\n" + run["stderr"]
        offsets = list(dict.fromkeys(re.findall(r"0x[0-9a-fA-F]{3,}", run["stdout"])))
        return {
            "ok": run["returncode"] == 0 and bool(offsets),
            "file": str(path),
            "level": level,
            "raw": raw,
            "offsets": offsets[:100],
            "output": run["stdout"][:12000],
            "stderr_tail": run["stderr"][-1000:],
        }
    except Exception as exc:
        LOG.exception("one_gadget failed")
        return _error("one_gadget_failed", f"{type(exc).__name__}: {exc}")
