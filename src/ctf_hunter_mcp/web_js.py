"""JavaScript bundle analysis for web challenges."""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

import requests
import urllib3
from bs4 import BeautifulSoup

LOG = logging.getLogger(__name__)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")
JWT_RE = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{0,}\b")
ENDPOINT_RE = re.compile(
    r"""(?:"|'|`)((?:https?://[^"'`\s<>]+)|(?:/(?:api|v\d+|admin|auth|login|logout|user|users|upload|flag|graphql|debug|internal|static|assets)[A-Za-z0-9_./?=&%{}$:-]*))(?:"|'|`)"""
)
SECRET_RE = re.compile(
    r"""(?i)(api[_-]?key|apikey|secret|token|password|passwd|auth[_-]?key|access[_-]?key)\s*[:=]\s*["']([^"'\r\n]{4,200})["']"""
)
SOURCE_MAP_RE = re.compile(r"sourceMappingURL=([^\s*]+)")


def fetch(url: str, timeout: float = 20.0, max_bytes: int = 2_000_000) -> dict[str, Any]:
    response = requests.get(url, timeout=timeout, verify=False, headers={"User-Agent": "ctf-hunter-mcp/0.2"})
    content = response.content[:max_bytes]
    return {
        "url": response.url,
        "status": response.status_code,
        "content_type": response.headers.get("content-type", ""),
        "text": content.decode(response.encoding or "utf-8", errors="replace"),
        "bytes": len(response.content),
    }


def script_urls(html: str, base_url: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for tag in soup.find_all("script"):
        src = tag.get("src")
        if src:
            urls.append(urljoin(base_url, src))
    return list(dict.fromkeys(urls))


def analyze_text(text: str, source: str) -> dict[str, Any]:
    endpoints = list(dict.fromkeys(match.group(1) for match in ENDPOINT_RE.finditer(text)))
    secrets = []
    for match in SECRET_RE.finditer(text):
        secrets.append({"name": match.group(1), "value": match.group(2)[:200]})
    endpoints = [item for item in endpoints if len(item) < 500][:300]
    return {
        "source": source,
        "bytes": len(text),
        "endpoints": endpoints,
        "secrets": secrets[:50],
        "jwts": list(dict.fromkeys(JWT_RE.findall(text)))[:20],
        "source_maps": list(dict.fromkeys(match.group(1) for match in SOURCE_MAP_RE.finditer(text)))[:20],
        "flags": list(dict.fromkeys(FLAG_RE.findall(text)))[:20],
        "comments": re.findall(r"//\s*(.{8,120})", text)[:30],
    }


def analyze_url(url: str, *, fetch_scripts: bool = True, max_scripts: int = 10, max_bytes: int = 2_000_000, timeout: float = 20.0) -> dict[str, Any]:
    page = fetch(url, timeout=timeout, max_bytes=max_bytes)
    sources = [analyze_text(page["text"], page["url"])]
    scripts: list[str] = []
    if fetch_scripts and "html" in page["content_type"].lower() or (fetch_scripts and "<script" in page["text"].lower()):
        scripts = script_urls(page["text"], page["url"])[: max(1, min(int(max_scripts), 30))]
        host = urlparse(page["url"]).netloc
        for script in scripts:
            if urlparse(script).netloc not in {"", host}:
                continue
            try:
                item = fetch(script, timeout=timeout, max_bytes=max_bytes)
            except requests.RequestException as exc:
                sources.append({"source": script, "error": str(exc), "endpoints": [], "secrets": [], "jwts": [], "flags": []})
                continue
            sources.append(analyze_text(item["text"], script))
    return {
        "ok": True,
        "url": page["url"],
        "status": page["status"],
        "page_bytes": page["bytes"],
        "scripts": scripts,
        "sources": sources,
        "endpoints": list(dict.fromkeys(item for source in sources for item in source.get("endpoints", [])))[:500],
        "secrets": [secret for source in sources for secret in source.get("secrets", [])][:100],
        "jwts": list(dict.fromkeys(item for source in sources for item in source.get("jwts", [])))[:30],
        "flags": list(dict.fromkeys(item for source in sources for item in source.get("flags", [])))[:30],
    }


def analyze_path(path: Path, max_bytes: int = 2_000_000) -> dict[str, Any]:
    files: list[Path] = []
    if path.is_dir():
        files = sorted(item for item in path.rglob("*.js") if item.is_file())[:50]
    else:
        files = [path]
    sources = []
    for item in files:
        try:
            text = item.read_text(encoding="utf-8", errors="replace")[:max_bytes]
        except OSError as exc:
            sources.append({"source": str(item), "error": str(exc)})
            continue
        sources.append(analyze_text(text, str(item)))
    return {
        "ok": True,
        "path": str(path),
        "files": [str(item) for item in files],
        "sources": sources,
        "endpoints": list(dict.fromkeys(item for source in sources for item in source.get("endpoints", [])))[:500],
        "secrets": [secret for source in sources for secret in source.get("secrets", [])][:100],
        "jwts": list(dict.fromkeys(item for source in sources for item in source.get("jwts", [])))[:30],
        "flags": list(dict.fromkeys(item for source in sources for item in source.get("flags", [])))[:30],
    }
