"""MCP tool for Volatility 3 memory-image triage."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import memory
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


@mcp.tool()
def memory_triage(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    plugins: list[str] | None = None,
    plugin: str = "",
    extra_args: str = "",
    timeout: float = 300.0,
) -> dict[str, Any]:
    """Run Volatility 3 plugins against a memory image.

    Defaults to ``banners.Banners`` to identify the OS. Common follow-ups:
    ``windows.pslist``, ``windows.cmdline``, ``windows.netscan``,
    ``windows.filescan``, ``windows.hashdump``, ``linux.pslist``,
    ``linux.bash``. Supply up to six plugins per call.
    """
    try:
        if relative_path:
            challenge = get_runtime().db.get_challenge(challenge_id) if challenge_id else None
            if not challenge:
                raise ValueError("relative_path requires a challenge_id")
            path = resolve_attachment(challenge, relative_path)
        elif file_path:
            candidate = Path(file_path).expanduser()
            if not candidate.is_absolute():
                candidate = Path.cwd() / candidate
            path = validate_import_path(candidate, get_runtime().settings)
        else:
            raise ValueError("provide relative_path or file_path")
        selected = plugins or ([plugin] if plugin else ["banners.Banners"])
        selected = [str(item) for item in selected][:6]
        result = memory.memory_triage(path, selected, timeout=timeout, extra_args=extra_args)
        if challenge_id and result.get("flags"):
            get_runtime().db.add_finding(
                challenge_id,
                kind="memory_flag",
                value=result["flags"][0],
                source="memory_triage",
                confidence=0.85,
                metadata={"plugins": selected, "image": str(path)},
            )
        return result
    except Exception as exc:
        LOG.exception("memory_triage failed")
        return _error("memory_triage_failed", f"{type(exc).__name__}: {exc}")
