"""Persistent HTTP sessions, parallel requests, and barcode decoding.

The browser automation sandbox is the right tool for JavaScript apps, but most
web CTF work is faster with a raw HTTP session that keeps cookies, auth headers,
redirect history, and response bodies. This module provides that lightweight
runtime plus a direct QR/barcode decoder.
"""

from __future__ import annotations

import base64
import json
import logging
import shutil
import subprocess
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests

LOG = logging.getLogger(__name__)


class WebRuntimeError(ValueError):
    pass


@dataclass
class HTTPSession:
    id: str
    base_url: str = ""
    verify_tls: bool = False
    timeout: float = 20.0
    challenge_id: str = ""
    headers: dict[str, str] = field(default_factory=dict)
    session: requests.Session = field(default_factory=requests.Session)
    created_at: float = field(default_factory=time.time)

    def info(self) -> dict[str, Any]:
        return {
            "session_id": self.id,
            "base_url": self.base_url,
            "challenge_id": self.challenge_id,
            "verify_tls": self.verify_tls,
            "timeout": self.timeout,
            "cookies": self.session.cookies.get_dict(),
            "headers": dict(self.session.headers),
            "created_at": self.created_at,
        }


class HTTPSessionManager:
    def __init__(self) -> None:
        self._sessions: dict[str, HTTPSession] = {}
        self._lock = threading.RLock()

    def open(
        self,
        *,
        base_url: str = "",
        headers: dict[str, str] | None = None,
        cookies: dict[str, str] | None = None,
        verify_tls: bool = False,
        timeout: float = 20.0,
        challenge_id: str = "",
    ) -> HTTPSession:
        session = requests.Session()
        session.verify = bool(verify_tls)
        session.headers.update(
            {
                "User-Agent": "ctf-hunter-mcp/0.2",
                "Accept": "*/*",
            }
        )
        if headers:
            session.headers.update({str(k): str(v) for k, v in headers.items()})
        if cookies:
            for name, value in cookies.items():
                session.cookies.set(str(name), str(value))
        item = HTTPSession(
            id=f"http_{uuid.uuid4().hex[:10]}",
            base_url=base_url.rstrip("/"),
            verify_tls=bool(verify_tls),
            timeout=max(1.0, float(timeout)),
            challenge_id=challenge_id,
            headers=dict(headers or {}),
            session=session,
        )
        with self._lock:
            self._sessions[item.id] = item
        return item

    def get(self, session_id: str) -> HTTPSession:
        with self._lock:
            item = self._sessions.get(session_id)
        if item is None:
            raise WebRuntimeError(f"unknown HTTP session: {session_id}")
        return item

    def close(self, session_id: str) -> bool:
        with self._lock:
            item = self._sessions.pop(session_id, None)
        if item is None:
            return False
        item.session.close()
        return True

    def list(self) -> list[dict[str, Any]]:
        with self._lock:
            return [item.info() for item in self._sessions.values()]


_SESSIONS = HTTPSessionManager()


def get_http_manager() -> HTTPSessionManager:
    return _SESSIONS


def _target_url(session: HTTPSession, url: str = "", path: str = "") -> str:
    target = (url or "").strip()
    if not target:
        target = (path or "").strip()
    if not target:
        target = session.base_url
    if target.startswith(("http://", "https://")):
        return target
    if not session.base_url:
        raise WebRuntimeError("relative URL requires a session base_url")
    return urljoin(session.base_url + "/", target.lstrip("/"))


def _response_record(
    response: requests.Response,
    *,
    max_body: int,
    challenge: dict | None = None,
    save_dir: Path | None = None,
) -> dict[str, Any]:
    content = response.content or b""
    truncated = len(content) > max_body
    body_bytes = content[:max_body]
    try:
        text = body_bytes.decode(response.encoding or "utf-8", errors="replace")
    except (LookupError, TypeError):
        text = body_bytes.decode("utf-8", errors="replace")
    record = {
        "url": response.url,
        "status": response.status_code,
        "reason": response.reason,
        "headers": dict(response.headers),
        "elapsed_ms": int(response.elapsed.total_seconds() * 1000),
        "history": [
            {"url": item.url, "status": item.status_code}
            for item in response.history
        ],
        "cookies": response.cookies.get_dict(),
        "body": text,
        "body_bytes": len(content),
        "body_truncated": truncated,
        "encoding": response.encoding or "",
    }
    if save_dir is not None:
        save_dir.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d_%H%M%S")
        name = f"http_{stamp}_{uuid.uuid4().hex[:4]}"
        (save_dir / f"{name}.bin").write_bytes(content)
        (save_dir / f"{name}.json").write_text(
            json.dumps({k: v for k, v in record.items() if k not in {"body"}}, indent=2),
            encoding="utf-8",
        )
        record["saved"] = str(save_dir / f"{name}.bin")
    return record


def request(
    session: HTTPSession,
    *,
    method: str = "GET",
    url: str = "",
    path: str = "",
    headers: dict[str, str] | None = None,
    params: dict[str, Any] | None = None,
    data: Any = None,
    json_body: Any = None,
    files: dict[str, Any] | None = None,
    allow_redirects: bool = True,
    timeout: float = 0.0,
    max_body: int = 200_000,
    challenge: dict | None = None,
) -> dict[str, Any]:
    target = _target_url(session, url=url, path=path)
    merged_headers = dict(headers or {})
    kwargs: dict[str, Any] = {
        "method": (method or "GET").upper(),
        "url": target,
        "headers": merged_headers or None,
        "params": params,
        "data": data,
        "files": files,
        "allow_redirects": bool(allow_redirects),
        "timeout": max(1.0, float(timeout or session.timeout)),
    }
    if json_body is not None:
        kwargs["json"] = json_body
    try:
        response = session.session.request(**kwargs)
    except requests.RequestException as exc:
        raise WebRuntimeError(f"HTTP request failed: {exc}") from exc
    save_dir = None
    if challenge:
        save_dir = Path(challenge["workspace"]) / "evidence" / "http"
    return _response_record(response, max_body=max_body, challenge=challenge, save_dir=save_dir)


def parallel_requests(
    requests_spec: list[dict[str, Any]],
    *,
    base_url: str = "",
    headers: dict[str, str] | None = None,
    verify_tls: bool = False,
    max_workers: int = 8,
    timeout: float = 20.0,
    max_body: int = 100_000,
) -> list[dict[str, Any]]:
    """Send independent requests concurrently, each with its own cookie jar."""
    results: list[dict[str, Any]] = []
    workers = max(1, min(int(max_workers), 32))

    def one(spec: dict[str, Any]) -> dict[str, Any]:
        session = _SESSIONS.open(
            base_url=base_url,
            headers={**(headers or {}), **{str(k): str(v) for k, v in (spec.get("headers") or {}).items()}},
            verify_tls=verify_tls,
            timeout=timeout,
        )
        try:
            result = request(
                session,
                method=str(spec.get("method", "GET")),
                url=str(spec.get("url", "")),
                path=str(spec.get("path", "")),
                params=spec.get("params"),
                data=spec.get("data"),
                json_body=spec.get("json"),
                allow_redirects=bool(spec.get("allow_redirects", True)),
                timeout=float(spec.get("timeout", timeout)),
                max_body=int(spec.get("max_body", max_body)),
            )
            result["request"] = {k: v for k, v in spec.items() if k not in {"data", "json"}}
            return result
        finally:
            _SESSIONS.close(session.id)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(one, spec) for spec in requests_spec[:200]]
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as exc:
                results.append({"ok": False, "error": f"{type(exc).__name__}: {exc}"})
    return results


def barcode_decode(path: Path, *, timeout: int = 30) -> dict[str, Any]:
    zbar = shutil.which("zbarimg")
    if not zbar:
        raise WebRuntimeError("zbarimg is not installed")
    proc = subprocess.run(
        [zbar, "-q", "--raw", str(path)],
        capture_output=True,
        text=True,
        timeout=max(1, min(int(timeout), 120)),
        check=False,
    )
    payloads = [line for line in (proc.stdout or "").splitlines() if line.strip()]
    return {
        "ok": proc.returncode == 0 and bool(payloads),
        "exit_code": proc.returncode,
        "payloads": payloads,
        "stderr": (proc.stderr or "")[-2000:],
    }
