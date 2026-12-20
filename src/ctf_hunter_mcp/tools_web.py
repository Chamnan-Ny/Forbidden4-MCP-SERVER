"""Stateful HTTP, barcode, and JWT tools for web challenges.

``browser_automation`` is the right tool for JavaScript-heavy apps. Most web
CTF work, however, is a sequence of raw HTTP requests where cookies, auth
headers, CSRF tokens, and redirects must survive between calls. The tools here
keep that state alive across MCP calls, add concurrent request fan-out, decode
QR/barcodes, and inspect/crack/forge JWTs.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import time
from pathlib import Path
from typing import Any

from . import web_runtime
from .app import mcp
from .runtime import get_runtime

LOG = logging.getLogger(__name__)

# Small built-in list for the common "JWT signed with a dictionary word" case.
WEAK_JWT_SECRETS = [
    "secret", "secretkey", "secret_key", "jwt", "jwtsecret", "jwt_secret",
    "key", "keyboard", "password", "password123", "admin", "administrator",
    "changeme", "change_me", "test", "testing", "dev", "development",
    "debug", "ctf", "flag", "challenge", "supersecret", "super_secret",
    "mysecret", "my_secret", "s3cr3t", "s3cret", "123456", "12345678",
    "qwerty", "letmein", "root", "toor", "aica", "cambo", "khmer",
]


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge_or_empty(challenge_id: str) -> dict[str, Any]:
    if not challenge_id:
        return {}
    record = get_runtime().db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + padding)


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _decode_json_segment(segment: str) -> Any:
    try:
        return json.loads(_b64url_decode(segment))
    except Exception:
        return None


def _split_jwt(token: str) -> tuple[str, str, str]:
    parts = (token or "").strip().split(".")
    if len(parts) != 3:
        raise ValueError("token is not a three-part JWT")
    return parts[0], parts[1], parts[2]


def _sign_jwt(header: dict[str, Any], payload: dict[str, Any], secret: str, algorithm: str) -> str:
    head = _b64url_encode(json.dumps(header, separators=(",", ":")).encode())
    body = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode())
    signing_input = f"{head}.{body}".encode()
    digest = {"HS256": hashlib.sha256, "HS384": hashlib.sha384, "HS512": hashlib.sha512}[algorithm]
    signature = hmac.new(secret.encode(), signing_input, digest).digest()
    return f"{head}.{body}.{_b64url_encode(signature)}"


def _crack_one(token: str, secrets: list[str]) -> dict[str, Any] | None:
    header_b64, payload_b64, signature_b64 = _split_jwt(token)
    header = _decode_json_segment(header_b64) or {}
    algorithm = str(header.get("alg", ""))
    if algorithm not in {"HS256", "HS384", "HS512"}:
        return None
    signing_input = f"{header_b64}.{payload_b64}".encode()
    digest = {"HS256": hashlib.sha256, "HS384": hashlib.sha384, "HS512": hashlib.sha512}[algorithm]
    wanted = _b64url_decode(signature_b64)
    for secret in secrets:
        candidate = hmac.new(secret.encode(), signing_input, digest).digest()
        if hmac.compare_digest(candidate, wanted):
            return {"secret": secret, "algorithm": algorithm}
    return None


@mcp.tool()
def http_session_start(
    challenge_id: str = "",
    base_url: str = "",
    headers: dict[str, str] | None = None,
    cookies: dict[str, str] | None = None,
    verify_tls: bool = False,
    timeout: float = 20.0,
) -> dict[str, Any]:
    """Open a stateful HTTP session that keeps cookies and headers between calls.

    ``base_url`` may be omitted when every request uses an absolute URL. Use the
    returned ``session_id`` with ``http_request``. The session lives in the MCP
    process until closed or the server restarts.
    """
    try:
        session = web_runtime.get_http_manager().open(
            base_url=base_url,
            headers=headers,
            cookies=cookies,
            verify_tls=verify_tls,
            timeout=timeout,
            challenge_id=challenge_id,
        )
        challenge = _challenge_or_empty(challenge_id)
        if challenge:
            get_runtime().db.add_finding(
                challenge_id,
                kind="http_session",
                value=base_url or "absolute-url session",
                source="http_session_start",
                confidence=0.5,
            )
        return {"ok": True, **session.info()}
    except Exception as exc:
        LOG.exception("http_session_start failed")
        return _error("http_session_start_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def http_request(
    session_id: str,
    method: str = "GET",
    url: str = "",
    path: str = "",
    headers: dict[str, str] | None = None,
    params: dict[str, Any] | None = None,
    data: Any = None,
    json_body: Any = None,
    files: dict[str, str] | None = None,
    allow_redirects: bool = True,
    timeout: float = 0.0,
    max_body: int = 200_000,
) -> dict[str, Any]:
    """Send one HTTP request through a stateful session.

    ``url`` may be absolute or relative to the session ``base_url``. ``data``
    is form-encoded when it is a dict and sent raw when it is a string.
    ``files`` maps a form field name to a local file path for multipart upload.
    The response body is truncated to ``max_body`` bytes.
    """
    try:
        manager = web_runtime.get_http_manager()
        session = manager.get(session_id)
        challenge = _challenge_or_empty(session.challenge_id)
        opened: list[Any] = []
        file_map: dict[str, Any] | None = None
        if files:
            file_map = {}
            for field, raw_path in files.items():
                file_path = Path(raw_path).expanduser()
                if not file_path.is_file():
                    raise ValueError(f"upload file not found: {raw_path}")
                handle = file_path.open("rb")
                opened.append(handle)
                file_map[str(field)] = (file_path.name, handle, "application/octet-stream")
        try:
            result = web_runtime.request(
                session,
                method=method,
                url=url,
                path=path,
                headers=headers,
                params=params,
                data=data,
                json_body=json_body,
                files=file_map,
                allow_redirects=allow_redirects,
                timeout=timeout,
                max_body=max_body,
                challenge=challenge or None,
            )
        finally:
            for handle in opened:
                try:
                    handle.close()
                except Exception:
                    pass
        if session.challenge_id:
            db = get_runtime().db
            db.add_finding(
                session.challenge_id,
                kind="http_exchange",
                value=f"{result.get('status')} {method.upper()} {result.get('url', '')}"[:500],
                source="http_request",
                confidence=0.5,
                metadata={
                    "status": result.get("status"),
                    "url": result.get("url"),
                    "saved": result.get("saved", ""),
                    "history": result.get("history", []),
                },
            )
        return {"ok": True, "session_id": session_id, **result}
    except Exception as exc:
        LOG.exception("http_request failed")
        return _error("http_request_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def http_parallel(
    requests: list[dict[str, Any]],
    base_url: str = "",
    headers: dict[str, str] | None = None,
    verify_tls: bool = False,
    max_workers: int = 8,
    timeout: float = 20.0,
    max_body: int = 100_000,
) -> dict[str, Any]:
    """Send independent HTTP requests concurrently, one cookie jar per request.

    Each item accepts ``method``, ``url`` or ``path``, ``headers``, ``params``,
    ``data``, ``json``, ``allow_redirects``, ``timeout``, and ``max_body``.
    Useful for endpoint discovery, parameter fuzzing, and race-condition probes.
    """
    try:
        results = web_runtime.parallel_requests(
            list(requests or [])[:200],
            base_url=base_url,
            headers=headers,
            verify_tls=verify_tls,
            max_workers=max_workers,
            timeout=timeout,
            max_body=max_body,
        )
        return {"ok": True, "count": len(results), "results": results}
    except Exception as exc:
        LOG.exception("http_parallel failed")
        return _error("http_parallel_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def http_session_list() -> dict[str, Any]:
    """List live HTTP sessions with their base URL, cookies, and headers."""
    try:
        sessions = web_runtime.get_http_manager().list()
        return {"ok": True, "count": len(sessions), "sessions": sessions}
    except Exception as exc:
        LOG.exception("http_session_list failed")
        return _error("http_session_list_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def http_session_close(session_id: str) -> dict[str, Any]:
    """Close a stateful HTTP session and drop its cookies."""
    try:
        closed = web_runtime.get_http_manager().close(session_id)
        return {"ok": True, "session_id": session_id, "closed": closed}
    except Exception as exc:
        LOG.exception("http_session_close failed")
        return _error("http_session_close_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def barcode_decode(
    challenge_id: str = "",
    relative_path: str = "",
    image_path: str = "",
    timeout: int = 30,
) -> dict[str, Any]:
    """Decode QR codes and barcodes with zbarimg.

    Use this before any image-stego rabbit hole: a QR in a challenge screenshot
    is a direct data channel, not noise.
    """
    try:
        from .tools_geolocation import _image_path

        path = _image_path(
            challenge_id=challenge_id,
            image_path=image_path,
            relative_path=relative_path,
        )
        result = web_runtime.barcode_decode(path, timeout=timeout)
        result["ok"] = bool(result.get("ok"))
        result["image"] = str(path)
        if challenge_id and result.get("payloads"):
            get_runtime().db.add_finding(
                challenge_id,
                kind="barcode",
                value=result["payloads"][0][:500],
                source="barcode_decode",
                confidence=0.85,
                metadata={"payloads": result["payloads"][:10]},
            )
        return result
    except Exception as exc:
        LOG.exception("barcode_decode failed")
        return _error("barcode_decode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def jwt_inspect(token: str) -> dict[str, Any]:
    """Decode a JWT header and payload, check expiry, and flag weak settings.

    Reports ``alg=none``, missing expiry, an ``admin`` claim, and other common
    CTF signals. It never invents a valid signature.
    """
    try:
        header_b64, payload_b64, signature_b64 = _split_jwt(token)
        header = _decode_json_segment(header_b64)
        payload = _decode_json_segment(payload_b64)
        signature_bytes = len(_b64url_decode(signature_b64)) if signature_b64 else 0
        now = int(time.time())
        expiry = payload.get("exp") if isinstance(payload, dict) else None
        issued = payload.get("iat") if isinstance(payload, dict) else None
        signals: list[str] = []
        algorithm = str((header or {}).get("alg", ""))
        if algorithm.lower() == "none":
            signals.append("alg=none: try an unsigned token")
        if signature_bytes == 0:
            signals.append("empty signature")
        if expiry is None:
            signals.append("no exp claim: token does not expire")
        elif isinstance(expiry, (int, float)) and expiry < now:
            signals.append(f"expired {now - int(expiry)}s ago")
        if isinstance(payload, dict):
            for claim in ("admin", "is_admin", "role", "isAdmin"):
                if claim in payload:
                    signals.append(f"privilege claim present: {claim}={payload[claim]!r}")
        return {
            "ok": True,
            "header": header,
            "payload": payload,
            "signature_bytes": signature_bytes,
            "algorithm": algorithm,
            "expires_in": (int(expiry) - now) if isinstance(expiry, (int, float)) else None,
            "issued_ago": (now - int(issued)) if isinstance(issued, (int, float)) else None,
            "signals": signals,
        }
    except Exception as exc:
        LOG.exception("jwt_inspect failed")
        return _error("jwt_inspect_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def jwt_crack(token: str, wordlist: str = "", extra_secrets: list[str] | None = None) -> dict[str, Any]:
    """Try to recover an HMAC JWT secret from a wordlist.

    Uses a built-in weak-secret list plus any supplied words or wordlist file.
    Works only for HS256/HS384/HS512 tokens.
    """
    try:
        secrets = list(dict.fromkeys([*(extra_secrets or []), *WEAK_JWT_SECRETS]))
        if wordlist:
            path = Path(wordlist).expanduser()
            if not path.is_file():
                raise ValueError(f"wordlist not found: {wordlist}")
            secrets.extend(
                line.strip()
                for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
                if line.strip()
            )
        secrets = list(dict.fromkeys(secrets))
        found = _crack_one(token, secrets)
        return {
            "ok": bool(found),
            "tried": len(secrets),
            "result": found,
            "hint": "" if found else "Try jwt_forge with alg=none, or an RS256->HS256 key-confusion attack if you have the public key.",
        }
    except Exception as exc:
        LOG.exception("jwt_crack failed")
        return _error("jwt_crack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def jwt_forge(
    token: str,
    claims: dict[str, Any] | None = None,
    secret: str = "",
    algorithms: list[str] | None = None,
    include_none: bool = True,
) -> dict[str, Any]:
    """Forge JWT variants from an existing token.

    Merges ``claims`` into the original payload and returns signed HS256/384/512
    tokens when ``secret`` is supplied, plus ``alg=none`` variants (empty and
    stripped signature). For authorized CTF targets only.
    """
    try:
        header_b64, payload_b64, _ = _split_jwt(token)
        header = _decode_json_segment(header_b64) or {}
        payload = _decode_json_segment(payload_b64) or {}
        if not isinstance(payload, dict):
            raise ValueError("payload is not a JSON object")
        payload = {**payload, **(claims or {})}
        variants: list[dict[str, Any]] = []
        if include_none:
            none_header = {**header, "alg": "none"}
            head = _b64url_encode(json.dumps(none_header, separators=(",", ":")).encode())
            body = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode())
            variants.append({"algorithm": "none", "signature": "empty", "token": f"{head}.{body}."})
            variants.append({"algorithm": "none", "signature": "stripped", "token": f"{head}.{body}"})
        if secret:
            wanted = algorithms or ["HS256"]
            for algorithm in wanted:
                algorithm = algorithm.upper()
                if algorithm not in {"HS256", "HS384", "HS512"}:
                    continue
                signed_header = {**header, "alg": algorithm, "typ": header.get("typ", "JWT")}
                variants.append({
                    "algorithm": algorithm,
                    "signature": "hmac",
                    "token": _sign_jwt(signed_header, payload, secret, algorithm),
                })
        return {"ok": True, "payload": payload, "count": len(variants), "variants": variants}
    except Exception as exc:
        LOG.exception("jwt_forge failed")
        return _error("jwt_forge_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def gopher_url(
    host: str,
    port: int,
    data: str,
    encoding: str = "raw",
) -> dict[str, Any]:
    """Build a gopher:// URL for SSRF pivots (Redis, FastCGI, MySQL, HTTP).

    ``data`` is raw text, hex, or base64. The payload is percent-encoded, so
    CRLF and binary bytes survive the URL. Example Redis command:
    ``*1\\r\\n$4\\r\\nPING\\r\\n`` (use hex for exact CRLF).
    """
    try:
        from urllib.parse import quote_from_bytes

        from . import crypto_attacks as ca

        raw = ca.decode_input(data, encoding if encoding != "raw" else "raw")
        encoded = quote_from_bytes(raw, safe="")
        url = f"gopher://{host}:{int(port)}/_{encoded}"
        return {
            "ok": True,
            "url": url,
            "host": host,
            "port": int(port),
            "bytes": len(raw),
            "payload_hex": raw.hex(),
            "hint": "Send this URL to the SSRF parameter; use a listener to confirm egress first.",
        }
    except Exception as exc:
        LOG.exception("gopher_url failed")
        return _error("gopher_url_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def php_filter_chain(
    code: str,
    resource: str = "php://temp",
) -> dict[str, Any]:
    """Generate a PHP filter chain that synthesizes ``code`` when included.

    Use when an LFI sinks into include/require and no upload or log path is
    available. Put the returned ``php://filter/...`` string in the parameter;
    the filters build the PHP source without any writable file.
    """
    try:
        from . import php_filter_chain as chain

        return chain.generate(code, resource=resource)
    except Exception as exc:
        LOG.exception("php_filter_chain failed")
        return _error("php_filter_chain_failed", f"{type(exc).__name__}: {exc}")
