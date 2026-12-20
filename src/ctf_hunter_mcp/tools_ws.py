"""MCP tool for WebSocket probing."""

from __future__ import annotations

import logging
from typing import Any

from . import ws_client
from .app import mcp

LOG = logging.getLogger(__name__)


@mcp.tool()
def ws_probe(
    url: str,
    messages: list[str] | None = None,
    headers: dict[str, str] | None = None,
    subprotocols: list[str] | None = None,
    timeout: float = 10.0,
    receive_count: int = 5,
) -> dict[str, Any]:
    """Connect to a WebSocket, send messages, and capture replies.

    Use it for real-time CTF apps, chat, and socket APIs. With no messages it
    only reads initial frames. ``headers`` adds cookies/auth; ``subprotocols``
    selects a negotiated protocol.
    """
    try:
        return ws_client.probe(
            url,
            messages,
            headers=headers,
            subprotocols=subprotocols,
            timeout=timeout,
            receive_count=receive_count,
        )
    except Exception as exc:
        LOG.exception("ws_probe failed")
        return {"ok": False, "error": {"code": "ws_probe_failed", "message": f"{type(exc).__name__}: {exc}"}}
