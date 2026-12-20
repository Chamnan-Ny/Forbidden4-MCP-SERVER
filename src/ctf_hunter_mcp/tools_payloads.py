"""MCP tool for the curated CTF payload reference."""

from __future__ import annotations

import logging
from typing import Any

from . import payloads
from .app import mcp

LOG = logging.getLogger(__name__)


@mcp.tool()
def payload_library(category: str = "", query: str = "", limit: int = 200) -> dict[str, Any]:
    """Look up curated payloads for SQLi, SSTI, LFI, SSRF, XXE, cmdi, upload,
    JWT, NoSQL, XSS, PHP, deserialization, and misc web cases.

    Filter by ``category`` and/or a free-text ``query``. Entries are starting
    points, not target-specific exploits; adapt parameter names and encoding.
    """
    try:
        items = payloads.search(category=category, query=query, limit=limit)
        return {
            "ok": True,
            "category": category,
            "query": query,
            "count": len(items),
            "categories": payloads.categories(),
            "payloads": items,
        }
    except Exception as exc:
        LOG.exception("payload_library failed")
        return {"ok": False, "error": {"code": "payload_library_failed", "message": f"{type(exc).__name__}: {exc}"}}
