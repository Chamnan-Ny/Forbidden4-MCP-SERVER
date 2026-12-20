"""Authorized, scope-locked web exploitation techniques."""

from __future__ import annotations

import http.cookiejar
import json
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

from .base import TechniqueContext, register

MAX_RESPONSE = 4 * 1024 * 1024
SAFE_PATHS = [
    "/", "/robots.txt", "/sitemap.xml", "/.well-known/security.txt", "/.git/HEAD",
    "/.env", "/backup.zip", "/www.zip", "/flag", "/flag.txt", "/admin", "/api",
    "/swagger.json", "/openapi.json", "/source", "/index.php", "/index.html",
]
SQL_ERRORS = (
    "sql syntax", "mysql_fetch", "sqlite error", "postgresql", "ora-", "odbc",
    "unclosed quotation", "quoted string not properly terminated", "syntax error",
)
LFI_MARKERS = ("root:x:0:0", "daemon:x:", "bin/bash", "bin/sh")


class _Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.scripts: list[str] = []
        self.forms: list[dict] = []
        self.comments: list[str] = []
        self._current_form: dict | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key.lower(): value or "" for key, value in attrs}
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
        if tag == "script" and values.get("src"):
            self.scripts.append(values["src"])
        if tag == "form":
            self._current_form = {
                "action": values.get("action", ""),
                "method": (values.get("method") or "GET").upper(),
                "inputs": [],
            }
        if tag in {"input", "textarea", "select"} and self._current_form is not None:
            self._current_form["inputs"].append(
                {"name": values.get("name", ""), "type": values.get("type", "text")}
            )

    def handle_endtag(self, tag: str) -> None:
        if tag == "form" and self._current_form is not None:
            self.forms.append(self._current_form)
            self._current_form = None

    def handle_comment(self, data: str) -> None:
        if data.strip():
            self.comments.append(data.strip()[:2000])


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _target(ctx: TechniqueContext) -> str:
    return (ctx.challenge.get("target") or "").strip()


def _scope_ok(target: str, url: str) -> bool:
    target_parsed = urllib.parse.urlparse(target)
    parsed = urllib.parse.urlparse(url)
    return parsed.scheme in ("http", "https") and parsed.netloc.lower() == target_parsed.netloc.lower()


def _fetch(
    ctx: TechniqueContext,
    path_or_url: str,
    *,
    method: str = "GET",
    data: str = "",
    headers: dict | None = None,
    timeout: int = 10,
    insecure: bool = False,
    opener: urllib.request.OpenerDirector | None = None,
) -> dict:
    target = _target(ctx)
    if not target:
        return {"ok": False, "error": "no target"}
    url = urllib.parse.urljoin(target, path_or_url)
    if not _scope_ok(target, url):
        return {"ok": False, "error": f"out_of_scope: {url}"}
    if opener is None:
        # Authorized challenge instances frequently use self-signed TLS
        # certificates (``https://host:port`` lab boxes). Scope is enforced by
        # ``_scope_ok`` above; certificate verification is not security
        # evidence for flag recovery, so use an unverified TLS context.
        context = ssl._create_unverified_context()
        opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({}),
            _NoRedirect(),
            urllib.request.HTTPSHandler(context=context),
        )
    body = data.encode() if data else None
    request_headers = {"User-Agent": "ctf-hunter-mcp/0.1 (authorized challenge)", **(headers or {})}
    if body is not None and not any(key.lower() == "content-type" for key in request_headers):
        request_headers["Content-Type"] = "application/x-www-form-urlencoded"
    request = urllib.request.Request(url, data=body, method=method, headers=request_headers)
    try:
        with opener.open(request, timeout=min(timeout, 30)) as response:
            raw = response.read(MAX_RESPONSE)
            return {
                "ok": True,
                "url": url,
                "status": response.status,
                "headers": dict(response.headers.items()),
                "body": raw.decode("utf-8", errors="replace"),
                "bytes": len(raw),
            }
    except urllib.error.HTTPError as exc:
        try:
            body_text = exc.read(MAX_RESPONSE).decode("utf-8", errors="replace")
        except OSError:
            body_text = ""
        return {
            "ok": False,
            "url": url,
            "status": exc.code,
            "headers": dict(exc.headers.items()) if exc.headers else {},
            "body": body_text,
            "error": f"HTTP {exc.code}",
            "bytes": len(body_text),
        }
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return {"ok": False, "url": url, "error": str(exc), "status": 0, "body": "", "headers": {}}


JS_PATH_RE = re.compile(
    r"""["']((?:https?://[^"'\s<>]+)|(?:/[A-Za-z0-9_./?=&%:@~+-]{2,240}))["']"""
)
CRAWL_SKIP_WORDS = ("logout", "log-out", "signout", "sign-out", "delete", "destroy")
MAX_CRAWL_REQUESTS = 30


@register(
    id="web.recon",
    title="Scoped web reconnaissance",
    categories=["web"],
    priority=96,
    cost=2,
    requires_network=True,
    description=(
        "Fetch high-value paths, parse links/forms/comments, crawl discovered "
        "same-origin pages/JS endpoints, and scan response bodies/headers."
    ),
)
def web_recon(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result("web.recon", status="skipped", summary="Network access is disabled for this run.")
    target = _target(ctx)
    if not target:
        return ctx.result("web.recon", status="no_signal", summary="Challenge has no authorized target.")
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _NoRedirect(),
        urllib.request.HTTPCookieProcessor(jar),
        urllib.request.HTTPSHandler(context=ssl._create_unverified_context()),
    )
    candidates = []
    pages = []
    endpoints: set[str] = set()
    scripts: set[str] = set()
    queue: list[str] = []
    visited: set[str] = set()

    def enqueue(url: str) -> None:
        if not _scope_ok(target, url):
            return
        parsed = urllib.parse.urlparse(url)
        lowered = parsed.path.lower()
        if any(word in lowered for word in CRAWL_SKIP_WORDS):
            return
        endpoints.add(url)
        if lowered.endswith(".js"):
            scripts.add(url)
        else:
            queue.append(url)

    def harvest_js_paths(text: str, base: str) -> None:
        for match in JS_PATH_RE.finditer(text or ""):
            raw = match.group(1)
            if "{" in raw or raw.startswith(("data:", "javascript:", "#")):
                continue
            enqueue(urllib.parse.urljoin(base, raw))

    def process_response(label: str, result: dict, *, parse_html: bool = True) -> None:
        header_text = "\n".join(
            f"{key}: {value}" for key, value in (result.get("headers") or {}).items()
        )
        if header_text:
            candidates.extend(ctx.scan_text(header_text, f"web:{label}:headers"))
        pages.append({
            "path": label,
            "status": result.get("status"),
            "url": result.get("url"),
            "bytes": result.get("bytes", 0),
            "error": result.get("error", ""),
            "server": (result.get("headers") or {}).get("Server", ""),
        })
        base_url = result.get("url", target)
        for key, value in (result.get("headers") or {}).items():
            if str(key).lower() == "location" and value:
                enqueue(urllib.parse.urljoin(base_url, str(value)))
        body = result.get("body", "")
        if not body:
            return
        candidates.extend(ctx.scan_text(body, f"web:{label}"))
        harvest_js_paths(body, base_url)
        if not parse_html:
            return
        parser = _Parser()
        try:
            parser.feed(body)
        except Exception:  # noqa: BLE001
            pass
        for link in parser.links + parser.scripts:
            enqueue(urllib.parse.urljoin(base_url, link))
        for comment in parser.comments[:20]:
            candidates.extend(ctx.scan_text(comment, f"web-comment:{label}"))
        for form in parser.forms[:10]:
            ctx.add_finding("web_form", json.dumps(form)[:4000], f"web:{label}", confidence=0.6)
            if str(form.get("method") or "GET").upper() == "GET" and form.get("action"):
                enqueue(urllib.parse.urljoin(base_url, str(form["action"])))
        title = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
        ctx.add_finding(
            "web_page",
            label,
            f"web:{label}",
            confidence=0.5,
            metadata={
                "status": result.get("status"),
                "bytes": result.get("bytes", 0),
                "title": title.group(1)[:200] if title else "",
            },
        )

    for path in SAFE_PATHS:
        url = urllib.parse.urljoin(target, path)
        visited.add(url)
        process_response(path, _fetch(ctx, path, opener=opener))
    extra_requests = 0
    while (scripts or queue) and extra_requests < MAX_CRAWL_REQUESTS:
        if scripts:
            url = sorted(scripts)[0]
            scripts.remove(url)
        else:
            url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)
        extra_requests += 1
        result = _fetch(ctx, url, opener=opener)
        if url.lower().split("?", 1)[0].endswith(".js"):
            label = urllib.parse.urlparse(url).path
            body = result.get("body", "")
            if body:
                candidates.extend(ctx.scan_text(body, f"web-js:{url}"))
                harvest_js_paths(body, url)
            pages.append({
                "path": label,
                "status": result.get("status"),
                "url": result.get("url"),
                "bytes": result.get("bytes", 0),
                "error": result.get("error", ""),
                "server": (result.get("headers") or {}).get("Server", ""),
            })
        else:
            process_response(urllib.parse.urlparse(url).path or url, result)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "web.recon",
        summary=(
            f"Fetched {len(pages)} paths, crawled {extra_requests} endpoint(s), "
            f"{len(endpoints)} links, {len(scripts)} pending scripts, "
            f"{len(unique)} candidate(s)."
        ),
        output={
            "pages": pages[:80],
            "endpoints": sorted(endpoints)[:150],
            "scripts": sorted(scripts)[:50],
        },
        candidates=list(unique.values()),
    )


GRAPHQL_PATHS = ("/graphql", "/api/graphql", "/v1/graphql", "/query")
GRAPHQL_QUERY = (
    "{__schema{queryType{name} mutationType{name} "
    "types{name kind description fields{name args{name} "
    "type{name kind}}}}}"
)


def _graphql_endpoints(ctx: TechniqueContext, target: str) -> list[str]:
    endpoints: list[str] = []
    parsed = urllib.parse.urlparse(target)
    if "graphql" in parsed.path.lower():
        endpoints.append(parsed.path or "/graphql")
    root = _fetch(ctx, "/")
    body = root.get("body", "")
    for match in re.findall(
        r"(/[A-Za-z0-9_./?=&-]*graphql[A-Za-z0-9_./?=&-]*)", body, re.I
    ):
        endpoints.append(match)
    for match in re.findall(
        r"[\"']([^\"']*graphql[^\"']*)[\"']", body, re.I
    ):
        if match.startswith("/"):
            endpoints.append(match)
    endpoints.extend(GRAPHQL_PATHS)
    return list(dict.fromkeys(endpoints))[:6]


@register(
    id="web.graphql",
    title="GraphQL introspection and query execution",
    categories=["web"],
    priority=95,
    cost=2,
    requires_network=True,
    description=(
        "Detect GraphQL endpoints, POST an introspection query, and scan "
        "schema descriptions and returned data for flags."
    ),
)
def web_graphql(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result(
            "web.graphql",
            status="skipped",
            summary="Network access is disabled for this run.",
        )
    target = _target(ctx)
    if not target:
        return ctx.result(
            "web.graphql", status="no_signal", summary="No target."
        )
    results: list[dict] = []
    candidates: list[dict] = []
    for path in _graphql_endpoints(ctx, target):
        payload = json.dumps({"query": GRAPHQL_QUERY})
        response = _fetch(
            ctx,
            path,
            method="POST",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            timeout=10,
        )
        body = response.get("body", "")
        if not body:
            continue
        is_graphql = False
        try:
            parsed = json.loads(body)
            is_graphql = isinstance(parsed, dict) and (
                "data" in parsed or "errors" in parsed
            )
        except json.JSONDecodeError:
            parsed = None
        if (
            not is_graphql
            and "__schema" not in body
            and "graphql" not in body.lower()
        ):
            continue
        found = ctx.scan_text(body, f"graphql:{path}")
        candidates.extend(found)
        results.append(
            {
                "path": path,
                "url": response.get("url", ""),
                "status": response.get("status"),
                "bytes": len(body),
                "graphql": is_graphql,
                "candidates": len(found),
                "preview": body[:1000],
            }
        )
        if found:
            break
    if not results:
        return ctx.result(
            "web.graphql",
            status="no_signal",
            summary="No GraphQL endpoint responded.",
        )
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "web.graphql",
        summary=(
            f"Introspected {len(results)} GraphQL endpoint(s); "
            f"{len(unique)} candidate(s)."
        ),
        output={"endpoints": results[:10]},
        candidates=list(unique.values()),
    )


@register(
    id="web.parameter_probes",
    title="Conservative injection probes",
    categories=["web"],
    priority=82,
    cost=3,
    requires_network=True,
    description="Test discovered query parameters/forms for SQLi errors, LFI, SSTI, and command injection.",
)
def web_parameter_probes(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result("web.parameter_probes", status="skipped", summary="Network access is disabled for this run.")
    target = _target(ctx)
    if not target:
        return ctx.result("web.parameter_probes", status="no_signal", summary="No target.")
    root = _fetch(ctx, "/")
    if not root.get("body"):
        return ctx.result("web.parameter_probes", status="failed", summary="Could not fetch target root.", error=root.get("error", ""))
    parser = _Parser()
    try:
        parser.feed(root["body"])
    except Exception:
        pass
    base_url = root.get("url", target)
    parsed = urllib.parse.urlparse(base_url)
    baseline_params = dict(urllib.parse.parse_qsl(parsed.query))
    forms = parser.forms
    endpoints: list[dict] = []
    if baseline_params:
        endpoints.append({"url": base_url, "method": "GET", "names": list(baseline_params), "base": baseline_params})
    for form in forms[:10]:
        names = [item["name"] for item in form["inputs"] if item.get("name")]
        if not names:
            continue
        action = urllib.parse.urljoin(base_url, form.get("action") or "")
        if not _scope_ok(target, action):
            continue
        endpoints.append({
            "url": action,
            "method": form.get("method", "GET").upper(),
            "names": names,
            "base": {},
        })
    candidates = []
    probes = []
    injection_tests = [
        ("sqli", "'", "sql_error"),
        ("lfi", "../../../../etc/passwd", "lfi"),
        ("ssti", "{{7*7}}", "ssti"),
        ("cmdi", ";id", "cmdi"),
    ]
    for endpoint in endpoints:
        for param in endpoint["names"][:20]:
            for label, payload, detector in injection_tests:
                values = {name: "test" for name in endpoint["names"]}
                values.update(endpoint.get("base") or {})
                values[param] = payload
                if endpoint["method"] == "POST":
                    result = _fetch(ctx, endpoint["url"], method="POST", data=urllib.parse.urlencode(values))
                else:
                    separator = "&" if "?" in endpoint["url"] else "?"
                    result = _fetch(ctx, endpoint["url"] + separator + urllib.parse.urlencode(values))
                body = result.get("body", "")
                hit = False
                evidence = ""
                if detector == "sql_error" and any(marker in body.lower() for marker in SQL_ERRORS):
                    hit, evidence = True, "SQL error signature"
                elif detector == "lfi" and any(marker in body for marker in LFI_MARKERS):
                    hit, evidence = True, "passwd file signature"
                elif detector == "ssti" and "49" in body:
                    hit, evidence = True, "template arithmetic evaluated"
                elif detector == "cmdi" and re.search(r"uid=\d+\([^)]+\)\s+gid=\d+", body):
                    hit, evidence = True, "command output signature"
                candidates.extend(ctx.scan_text(body, f"web-probe:{param}:{label}"))
                probes.append({"param": param, "test": label, "hit": hit, "evidence": evidence,
                               "status": result.get("status"), "bytes": len(body),
                               "endpoint": endpoint["url"]})
                if hit:
                    ctx.add_finding("web_probe", f"{param}:{label}", endpoint["url"], confidence=0.75,
                                    metadata={"evidence": evidence, "request": endpoint["url"],
                                              "status": result.get("status"), "body_preview": body[:2000]})
    for form in forms:
        names = [item["name"] for item in form["inputs"] if item.get("name")]
        if not names:
            continue
        data = {name: "'" for name in names}
        action = urllib.parse.urljoin(base_url, form.get("action") or "")
        if not _scope_ok(target, action):
            continue
        if form.get("method") == "POST":
            result = _fetch(ctx, action, method="POST", data=urllib.parse.urlencode(data))
        else:
            result = _fetch(ctx, action + "?" + urllib.parse.urlencode(data))
        body = result.get("body", "")
        candidates.extend(ctx.scan_text(body, f"web-form:{action}"))
        probes.append({"form": action, "method": form.get("method"), "status": result.get("status"),
                       "sql_error": any(marker in body.lower() for marker in SQL_ERRORS)})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "web.parameter_probes",
        summary=f"Ran {len(probes)} conservative probes; {sum(1 for p in probes if p.get('hit'))} hit(s); {len(unique)} candidate(s).",
        output={"probes": probes[:100]},
        candidates=list(unique.values()),
    )


@register(
    id="web.api_surface",
    title="API/source surface review",
    categories=["web"],
    priority=74,
    cost=2,
    requires_network=True,
    description="Review OpenAPI/Swagger and common API endpoints, then scan responses.",
)
def web_api_surface(ctx: TechniqueContext):
    if not ctx.budget.get("allow_network"):
        return ctx.result("web.api_surface", status="skipped", summary="Network access is disabled for this run.")
    candidates = []
    surfaces = []
    for path in ("/openapi.json", "/swagger.json", "/api-docs", "/v2/api-docs", "/swagger-ui.html", "/api"):
        result = _fetch(ctx, path)
        body = result.get("body", "")
        if not body:
            continue
        candidates.extend(ctx.scan_text(body, f"api:{path}"))
        entry = {"path": path, "status": result.get("status"), "bytes": len(body)}
        if body.lstrip().startswith("{"):
            try:
                parsed = json.loads(body)
                entry["title"] = parsed.get("info", {}).get("title", "")
                entry["paths"] = list(parsed.get("paths", {}).keys())[:100]
                surfaces.append(entry)
            except json.JSONDecodeError:
                pass
        surfaces.append(entry)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "web.api_surface",
        summary=f"Reviewed {len(surfaces)} API surface(s).",
        output={"surfaces": surfaces[:20]},
        candidates=list(unique.values()),
    )
