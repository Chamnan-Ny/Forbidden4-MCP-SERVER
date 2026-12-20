"""MCP tools for directory fuzzing, sqlmap, and SSTI probing.

Every tool here is an *active* network action, so each one runs the same
authorization gate before a single packet leaves the process:

1. the caller must pass ``allow_network=true`` (or have it enabled globally);
2. the URL must match the ``target`` stored on the challenge;
3. metadata/link-local addresses are always refused.

See :mod:`ctf_hunter_mcp.scope` for the matching rules.
"""

from __future__ import annotations

import logging
from typing import Any

from . import scope, web_scan
from .app import mcp
from .runtime import get_runtime

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _authorize(
    url: str,
    challenge_id: str,
    *,
    allow_network: bool,
    allow_unlisted: bool,
    allow_private: bool,
) -> dict[str, Any]:
    """Return scope metadata or raise :class:`scope.ScopeError`.

    A tool call fails closed: if the challenge cannot be resolved, or if the
    URL does not match its stored target, nothing is sent.
    """
    runtime = get_runtime()
    if not (allow_network or runtime.settings.allow_network):
        raise scope.ScopeError(
            "network_not_authorized",
            "active network tools require allow_network=true",
            "this is an opt-in action; confirm the target is in scope first",
        )
    target = ""
    if challenge_id:
        challenge = runtime.db.get_challenge(challenge_id)
        if not challenge:
            raise scope.ScopeError(
                "unknown_challenge", f"challenge not found: {challenge_id}"
            )
        target = str(challenge.get("target") or "")
    return scope.enforce(
        target,
        url,
        allow_unlisted=allow_unlisted,
        allow_private=allow_private or runtime.settings.allow_private_targets,
    )


def _record(challenge_id: str, kind: str, value: str, metadata: dict[str, Any]) -> None:
    if not challenge_id or not value:
        return
    try:
        get_runtime().db.add_finding(
            challenge_id,
            kind=kind,
            value=value[:1000],
            source="web_scan",
            confidence=0.7,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record web finding", exc_info=True)


@mcp.tool()
def web_fuzz(
    url: str,
    challenge_id: str = "",
    wordlist: str = "",
    extensions: str = ".php,.html,.txt,.bak",
    method: str = "GET",
    data: str = "",
    headers: dict[str, str] | None = None,
    cookies: str = "",
    threads: int = 40,
    timeout: float = 180.0,
    request_timeout: int = 10,
    match_status: str = "",
    filter_status: str = "404",
    filter_size: str = "",
    follow_redirects: bool = False,
    allow_network: bool = False,
    allow_unlisted: bool = False,
    allow_private: bool = False,
) -> dict[str, Any]:
    """Fuzz a URL path or parameter with ffuf and return status/length results.

    Put ``FUZZ`` in the URL (for example ``http://host/FUZZ`` or
    ``http://host/api?file=FUZZ``). Defaults filter 404 responses and try
    .php/.html/.txt/.bak extensions.

    The URL must match the challenge target (when ``challenge_id`` is given)
    and ``allow_network=true`` is required. Nothing is sent otherwise.
    """
    try:
        scope_info = _authorize(
            url,
            challenge_id,
            allow_network=allow_network,
            allow_unlisted=allow_unlisted,
            allow_private=allow_private,
        )
        result = web_scan._ffuf(url, {
            "wordlist": wordlist,
            "extensions": extensions,
            "method": method,
            "data": data,
            "headers": headers,
            "cookies": cookies,
            "threads": threads,
            "timeout": timeout,
            "request_timeout": request_timeout,
            "match_status": match_status,
            "filter_status": filter_status,
            "filter_size": filter_size,
            "follow_redirects": follow_redirects,
        })
        hits = [item for item in result.get("results", []) if item.get("status") not in (404,)]
        if challenge_id and hits:
            _record(
                challenge_id,
                "web_fuzz",
                f"{len(hits)} paths; first={hits[0].get('url', '')} [{hits[0].get('status')}]",
                {"count": len(hits), "sample": hits[:20], "scope": scope_info},
            )
        return {"ok": True, "hit_count": len(hits), "scope": scope_info, **result}
    except scope.ScopeError as exc:
        return exc.as_result()
    except Exception as exc:
        LOG.exception("web_fuzz failed")
        return _error("web_fuzz_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sqlmap_scan(
    url: str,
    challenge_id: str = "",
    data: str = "",
    cookie: str = "",
    action: str = "detect",
    level: int = 2,
    risk: int = 1,
    threads: int = 4,
    dbms: str = "",
    technique: str = "",
    tamper: str = "",
    db: str = "",
    table: str = "",
    columns: str = "",
    crawl_depth: int = 0,
    timeout: float = 300.0,
    allow_network: bool = False,
    allow_unlisted: bool = False,
    allow_private: bool = False,
) -> dict[str, Any]:
    """Run sqlmap in batch mode against an authorized URL.

    ``action`` is ``detect``, ``dbs``, ``tables``, or ``dump``. Keep ``risk`` at
    1 and ``level`` at 2 for a first pass; raise them only when the target is
    stable. Output directories are temporary and returned for inspection.

    ``action="dump"`` extracts data and is refused unless ``allow_network=true``
    and the URL matches the challenge target.
    """
    try:
        scope_info = _authorize(
            url,
            challenge_id,
            allow_network=allow_network,
            allow_unlisted=allow_unlisted,
            allow_private=allow_private,
        )
        result = web_scan._sqlmap(url, {
            "data": data,
            "cookie": cookie,
            "action": action,
            "level": level,
            "risk": risk,
            "threads": threads,
            "dbms": dbms,
            "technique": technique,
            "tamper": tamper,
            "db": db,
            "table": table,
            "columns": columns,
            "crawl_depth": crawl_depth,
            "timeout": timeout,
        })
        result.setdefault("scope", scope_info)
        if challenge_id and result.get("vulnerable"):
            _record(
                challenge_id,
                "sql_injection",
                "; ".join(result.get("injection_evidence", [])[:5]),
                {"url": url, "action": action, "scope": scope_info},
            )
        return result
    except scope.ScopeError as exc:
        return exc.as_result()
    except Exception as exc:
        LOG.exception("sqlmap_scan failed")
        return _error("sqlmap_scan_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def ssti_probe(
    url: str,
    param: str,
    challenge_id: str = "",
    method: str = "GET",
    data: Any = None,
    headers: dict[str, str] | None = None,
    cookies: dict[str, str] | None = None,
    timeout: float = 15.0,
    exploit: bool = False,
    allow_network: bool = False,
    allow_unlisted: bool = False,
    allow_private: bool = False,
) -> dict[str, Any]:
    """Probe one parameter for server-side template injection.

    Sends arithmetic markers for Jinja2/Twig/Freemarker/ERB. Command-execution
    payloads (``id``) run only when ``exploit=true`` is passed explicitly
    *and* a marker evaluates. The URL must match the challenge target and
    ``allow_network=true`` is required.
    """
    try:
        scope_info = _authorize(
            url,
            challenge_id,
            allow_network=allow_network,
            allow_unlisted=allow_unlisted,
            allow_private=allow_private,
        )
        result = web_scan.ssti_probe(
            url,
            param,
            method=method,
            data=data,
            headers=headers,
            cookies=cookies,
            timeout=timeout,
            exploit=exploit,
        )
        result["scope"] = scope_info
        if challenge_id and result.get("hit"):
            hit = next(item for item in result["probes"] if item.get("hit"))
            _record(
                challenge_id,
                "ssti",
                f"{param}={hit.get('payload')}",
                {"url": url, "engine": hit.get("engine"), "scope": scope_info},
            )
        return result
    except scope.ScopeError as exc:
        return exc.as_result()
    except Exception as exc:
        LOG.exception("ssti_probe failed")
        return _error("ssti_probe_failed", f"{type(exc).__name__}: {exc}")
