"""MCP tools for the central specialist registry.

The central server intentionally exposes a small proxy surface, not hundreds of
mirrored tools. Agents discover specialist tools, then call them by name.
"""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path
from typing import Any

from .app import mcp
from .classifier import classify
from .playbooks import PlaybookStore
from .runtime import get_runtime
from .specialists import execute_mapped_steps, map_playbook_steps

LOG = logging.getLogger(__name__)


def _manager():
    return get_runtime().specialists


def _refresh_all(manager) -> dict:
    results = []
    for spec_id in manager.specs:
        results.append(manager.connect(spec_id, refresh=False))
    return {
        "ok": all(item.get("status") in ("connected", "missing_env", "disabled") for item in results),
        "servers": results,
        "registry": manager.status(),
    }


_CONTEXT_ARG_NAMES = {
    "query", "text", "input", "prompt", "description", "question",
    "keyword", "search", "target", "url", "host", "challenge_id",
    "file", "path", "filename",
}


def _tool_arguments(
    tool: dict[str, Any],
    context: dict[str, Any],
    explicit: dict[str, Any],
) -> tuple[dict[str, Any], list[str]]:
    schema = tool.get("input_schema") if isinstance(tool.get("input_schema"), dict) else {}
    properties = schema.get("properties") if isinstance(schema.get("properties"), dict) else {}
    required = [str(item) for item in (schema.get("required") or [])]
    args: dict[str, Any] = {}
    for key, value in (explicit or {}).items():
        if not properties or key in properties:
            args[key] = value
    for key in required:
        if key in args:
            continue
        value = context.get(key)
        if value not in (None, "", []):
            args[key] = value
    for key in properties:
        if key in args:
            continue
        if key in _CONTEXT_ARG_NAMES and context.get(key) not in (None, "", []):
            args[key] = context[key]
    missing = [key for key in required if key not in args]
    return args, missing


def _challenge_context(runtime, challenge_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    challenge = runtime.db.get_challenge(challenge_id) if challenge_id else None
    if not challenge:
        return {}, {}
    attachments = runtime.db.list_attachments(challenge_id)
    classification = runtime.db.latest_classification(challenge_id)
    if not classification:
        try:
            hints = json.loads(challenge.get("hints_json") or "[]")
        except Exception:
            hints = []
        classification = classify(
            description=challenge.get("description", ""),
            hints=hints if isinstance(hints, list) else [],
            attachments=attachments,
            requested=challenge.get("category", "auto"),
        )
    return challenge, {
        "attachments": attachments,
        "classification": classification,
    }


@mcp.tool()
def list_specialists(category: str = "", refresh: bool = False) -> dict[str, Any]:
    """List connected/available specialist MCP servers and their tool counts.

    Args:
        category: Optional CTF category filter: crypto, web, pwn, reverse,
            forensics, stego, osint, misc.
        refresh: Start/initialize every configured server before listing. This
            may take a minute; VolPilot stays unavailable without a memory image.
    """
    try:
        manager = _manager()
        manager.reload_config()
        if refresh:
            _refresh_all(manager)
        statuses = manager.status()["servers"]
        if category:
            from .specialists import normalize_category
            wanted = normalize_category(category)
            statuses = [item for item in statuses if wanted in item.get("categories", [])]
        return {
            "ok": True,
            "category": category,
            "count": len(statuses),
            "servers": statuses,
            "profile": manager.profile_status(),
            "note": "Call search_specialist_tools(category=...) then call_specialist_tool(...).",
        }
    except Exception as exc:
        LOG.exception("list_specialists failed")
        return {"ok": False, "error": str(exc)}


@mcp.tool()
def specialist_health(server: str = "", refresh: bool = False) -> dict[str, Any]:
    """Check one or all specialist servers.

    With server=..., initializes that server and lists its tools. Without a
    server, returns cached status. Set refresh=True to initialize every server.
    """
    try:
        manager = _manager()
        manager.reload_config()
        if server:
            if refresh or server not in manager._sessions:
                manager.connect(server, refresh=refresh)
            return {"ok": True, "server": manager.status(server)}
        if refresh:
            _refresh_all(manager)
        return {"ok": True, **manager.status()}
    except Exception as exc:
        LOG.exception("specialist_health failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def refresh_specialist_registry(server: str = "") -> dict[str, Any]:
    """Initialize/reinitialize specialist servers and refresh the tool registry.

    Omit server to refresh all eight configured specialists. Failures are
    reported per server and do not stop other integrations.
    """
    try:
        manager = _manager()
        manager.reload_config()
        if server:
            return {"ok": True, "result": manager.connect(server, refresh=True)}
        return _refresh_all(manager)
    except Exception as exc:
        LOG.exception("refresh_specialist_registry failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def stop_specialist(server: str = "") -> dict[str, Any]:
    """Stop one live specialist process to free RAM. It restarts on demand."""
    try:
        manager = _manager()
        if not server:
            return {"ok": False, "error": "server is required"}
        return {"ok": True, "server": manager.stop(server)}
    except Exception as exc:
        LOG.exception("stop_specialist failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def search_specialist_tools(
    query: str = "",
    category: str = "",
    server: str = "",
    limit: int = 20,
    refresh: bool = False,
) -> dict[str, Any]:
    """Search the central registry of specialist tools.

    Args:
        query: Keywords such as lsb, rsa, rop, smb, pcap, ghidra.
        category: crypto, web, pwn, reverse, forensics, stego, osint, misc.
        server: Restrict to one specialist ID.
        limit: 1-100 results.
        refresh: Reconnect/refresh the selected server before searching.
    """
    try:
        manager = _manager()
        manager.reload_config()
        if server and (refresh or server not in manager._sessions):
            manager.connect(server, refresh=refresh)
        elif refresh:
            _refresh_all(manager)
        result = manager.search(query=query, category=category, server=server, limit=max(1, min(limit, 100)))
        if not result["tools"]:
            result["hint"] = (
                "No cached tools. Call list_specialists(refresh=true) or "
                "refresh_specialist_registry() once to initialize all specialists."
            )
        return {"ok": True, **result}
    except Exception as exc:
        LOG.exception("search_specialist_tools failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def call_specialist_tool(
    tool: str,
    arguments: dict | None = None,
    server: str = "",
    timeout_seconds: int = 0,
) -> dict[str, Any]:
    """Invoke a specialist tool through the central MCP connection.

    Use `server::tool` or pass server=... when names are ambiguous. Arguments
    are forwarded unchanged to the specialist; its result is returned with
    stdout/text and structured content. This preserves the original tool
    implementation.
    """
    try:
        manager = _manager()
        if server and server not in manager._sessions:
            manager.connect(server)
        return manager.call(
            tool=tool,
            arguments=arguments or {},
            server=server,
            timeout_seconds=timeout_seconds,
        )
    except Exception as exc:
        LOG.exception("call_specialist_tool failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}", "tool": tool, "server": server}


@mcp.tool()
def recommend_specialists(
    category: str = "",
    query: str = "",
    limit: int = 10,
) -> dict[str, Any]:
    """Recommend specialist servers/tools from category and playbook signals.

    Use this before searching manually. It combines the static category map,
    cached registry, and the challenge category. For live tool-level recall,
    follow with `search_specialist_tools`.
    """
    try:
        manager = _manager()
        return {"ok": True, **manager.recommend(category=category, query=query, limit=limit)}
    except Exception as exc:
        LOG.exception("recommend_specialists failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


# Alias used in some agent workflows.
specialists = list_specialists

@mcp.tool()
def specialist_cache_stats() -> dict[str, Any]:
    """Show the in-memory specialist result cache used to avoid duplicate calls."""
    try:
        manager = _manager()
        return {"ok": True, **manager.cache_stats()}
    except Exception as exc:
        LOG.exception("specialist_cache_stats failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def clear_specialist_cache() -> dict[str, Any]:
    """Clear cached specialist tool results."""
    try:
        return _manager().clear_cache()
    except Exception as exc:
        LOG.exception("clear_specialist_cache failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def orchestrate_specialists(
    challenge_id: str = "",
    query: str = "",
    category: str = "",
    tool_names: list[str] | None = None,
    arguments: dict | None = None,
    max_tools: int = 3,
    timeout_seconds: int = 60,
    max_total_seconds: int = 180,
    dry_run: bool = True,
    refresh: bool = False,
) -> dict[str, Any]:
    """Discover, select, and optionally invoke relevant specialist tools.

    The tool builds a challenge context, ranks specialist tools through the
    cached registry, validates required arguments, then calls the selected
    tools sequentially. Results are cached by the specialist manager; duplicate
    qualified names and repeated calls are suppressed. ``dry_run=true`` is the
    default so callers can inspect the selection before executing.
    """
    try:
        runtime = get_runtime()
        manager = _manager()
        challenge, context_info = _challenge_context(runtime, challenge_id)
        classification = context_info.get("classification") or {}
        attachments = context_info.get("attachments") or []
        category = category or str(classification.get("primary") or challenge.get("category") or "")
        if not query and challenge:
            query = " ".join(
                [
                    str(challenge.get("name") or ""),
                    str(challenge.get("description") or "")[:500],
                    " ".join(str(item) for item in classification.get("signals", [])[:10]),
                    " ".join(str(item.get("kind", "")) for item in attachments[:10]),
                ]
            )
        query = " ".join(query.split())[:1000]
        target = str(challenge.get("target") or "") if challenge else ""
        attachment_path = ""
        if len(attachments) == 1:
            raw = str(attachments[0].get("stored_path") or "")
            if raw:
                path = Path(raw)
                attachment_path = str(path if path.is_absolute() else Path(challenge.get("workspace", "")) / path)
        context = {
            "query": query,
            "text": query,
            "input": query,
            "prompt": query,
            "description": str(challenge.get("description") or "")[:1000] if challenge else query,
            "question": query,
            "keyword": query,
            "search": query,
            "target": target,
            "url": target if target.startswith(("http://", "https://")) else "",
            "host": target,
            "challenge_id": challenge_id,
            "file": attachment_path,
            "path": attachment_path,
            "filename": Path(attachment_path).name if attachment_path else "",
        }
        if refresh:
            recommendations = manager.recommend(category=category, query=query, limit=3).get("recommendations", [])
            for rec in recommendations[:2]:
                server = rec.get("server", "")
                if server:
                    manager.connect(server, refresh=False)
        selected: list[dict[str, Any]] = []
        skipped: list[dict[str, Any]] = []
        seen: set[str] = set()
        if tool_names:
            pool = manager.tools()
            for wanted in tool_names:
                for item in pool:
                    qualified = str(item.get("qualified_name") or f"{item.get('server')}::{item.get('tool')}")
                    if wanted in {qualified, item.get("tool")} and qualified not in seen:
                        seen.add(qualified)
                        selected.append(item)
                        break
        else:
            search = manager.search(query=query, category=category, limit=max(1, max_tools * 5))
            for item in search.get("tools", []):
                qualified = str(item.get("qualified_name") or f"{item.get('server')}::{item.get('tool')}")
                if qualified in seen:
                    continue
                seen.add(qualified)
                selected.append(item)
        prepared: list[dict[str, Any]] = []
        for item in selected:
            args, missing = _tool_arguments(item, context, arguments or {})
            if missing:
                skipped.append(
                    {
                        "tool": item.get("qualified_name") or item.get("tool"),
                        "reason": "missing required arguments",
                        "missing": missing,
                    }
                )
                continue
            prepared.append(
                {
                    "tool": item.get("qualified_name") or item.get("tool"),
                    "server": item.get("server"),
                    "name": item.get("tool"),
                    "category": item.get("category"),
                    "description": str(item.get("description") or "")[:500],
                    "arguments": args,
                }
            )
            if len(prepared) >= max(1, min(max_tools, 10)):
                break
        if dry_run:
            return {
                "ok": True,
                "dry_run": True,
                "challenge_id": challenge_id,
                "category": category,
                "query": query,
                "classification": classification,
                "selected": prepared,
                "skipped": skipped,
                "cache": manager.cache_stats(),
                "next": "Call again with dry_run=false to invoke the selected tools.",
            }
        started = time.monotonic()
        max_total_seconds = max(1, min(int(max_total_seconds), 900))
        results: list[dict[str, Any]] = []
        for item in prepared:
            if time.monotonic() - started >= max_total_seconds:
                skipped.append({"tool": item["tool"], "reason": "total time budget exhausted"})
                break
            result = manager.call(
                item["tool"],
                arguments=item["arguments"],
                timeout_seconds=timeout_seconds,
                server=item.get("server", ""),
            )
            results.append({"tool": item["tool"], "arguments": item["arguments"], "result": result})
        combined = "\n\n".join(
            f"[{entry['tool']}]\n{str((entry.get('result') or {}).get('text') or '')[:20000]}"
            for entry in results
        )
        return {
            "ok": any((entry.get("result") or {}).get("ok") for entry in results),
            "dry_run": False,
            "challenge_id": challenge_id,
            "category": category,
            "query": query,
            "classification": classification,
            "selected": prepared,
            "skipped": skipped,
            "results": results,
            "combined_text": combined[:60_000],
            "cache": manager.cache_stats(),
            "elapsed_seconds": round(time.monotonic() - started, 2),
        }
    except Exception as exc:
        LOG.exception("orchestrate_specialists failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


@mcp.tool()
def map_playbook_tools(
    playbook_id: str,
    limit: int = 12,
    execute: bool = False,
    arguments_by_step: dict | None = None,
    dry_run: bool = True,
) -> dict[str, Any]:
    """Map an existing playbook's ordered steps to specialist MCP tools.

    Mapping is read-only. Set ``execute=true`` to invoke the first usable
    candidate per step; ``dry_run`` defaults to true so the selection can be
    inspected first. Identical ``(server, tool, arguments)`` calls are skipped
    and the specialist result cache is reused.
    """
    try:
        runtime = get_runtime()
        store = PlaybookStore(runtime.settings)
        playbook = store.get_playbook(playbook_id)
        if not playbook:
            return {"ok": False, "error": "playbook not found", "playbook_id": playbook_id}
        manager = _manager()
        mapping = map_playbook_steps(playbook, manager, limit=limit)
        if not execute:
            return {"ok": True, "playbook_id": playbook_id, "mapping": mapping}
        result = execute_mapped_steps(
            mapping,
            manager,
            arguments_by_step=arguments_by_step or {},
            dry_run=dry_run,
        )
        return {"ok": result.get("ok", True), "playbook_id": playbook_id, **result}
    except Exception as exc:
        LOG.exception("map_playbook_tools failed")
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
