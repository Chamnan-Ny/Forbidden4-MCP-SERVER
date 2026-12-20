"""MCP tool for JavaScript bundle/source analysis."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import web_js
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


@mcp.tool()
def js_analyze(
    url: str = "",
    challenge_id: str = "",
    file_path: str = "",
    relative_path: str = "",
    fetch_scripts: bool = True,
    max_scripts: int = 10,
    max_bytes: int = 2_000_000,
    timeout: float = 20.0,
) -> dict[str, Any]:
    """Extract endpoints, secrets, JWTs, source maps, and flags from JavaScript.

    Pass a page ``url`` to fetch the HTML and its same-origin script bundles, or
    a local JS file/directory. Useful when the API surface is hidden in a
    minified bundle or a source map leaks the original code.
    """
    try:
        if url:
            result = web_js.analyze_url(
                url,
                fetch_scripts=fetch_scripts,
                max_scripts=max_scripts,
                max_bytes=max_bytes,
                timeout=timeout,
            )
        else:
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
                raise ValueError("provide url, relative_path, or file_path")
            result = web_js.analyze_path(path, max_bytes=max_bytes)
        if challenge_id and (result.get("flags") or result.get("secrets")):
            get_runtime().db.add_finding(
                challenge_id,
                kind="js_analysis",
                value=(result.get("flags") or [""])[0] or f"{len(result.get('secrets', []))} secret-like assignments",
                source="js_analyze",
                confidence=0.7,
                metadata={
                    "endpoints": result.get("endpoints", [])[:50],
                    "secrets": result.get("secrets", [])[:20],
                    "jwts": result.get("jwts", [])[:10],
                },
            )
        return result
    except Exception as exc:
        LOG.exception("js_analyze failed")
        return _error("js_analyze_failed", f"{type(exc).__name__}: {exc}")
