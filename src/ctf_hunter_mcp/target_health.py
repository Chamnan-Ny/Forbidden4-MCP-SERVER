"""Authorized-target health checks, fallback detection, and backoff hints.

Instanced CTF endpoints frequently degrade into an HTTP reverse proxy that
answers every TCP connection with ``HTTP/1.1 404`` or a Go/pingora fallback
page.  That is not a solvable protocol error: it means the instance expired,
the host was banned, or the port is no longer routed to the challenge.  This
module distinguishes those states from a healthy JSON-line service so the
caller can pause instead of burning connections.
"""

from __future__ import annotations

import json
import socket
import ssl
import time
from dataclasses import dataclass, field
from typing import Any

from .ecb_oracle import (
    OracleError,
    OracleTimeout,
    ParsedTarget,
    SocketTransport,
    classify_service_response,
    parse_target,
)

__all__ = ["TargetHealth", "check_target", "describe_exception", "retry_delay"]

_HTTP_FALLBACK_MARKERS = (
    "http/1.0",
    "http/1.1",
    "http/2",
    "404 page not found",
    "bad gateway",
    "service unavailable",
    "application not found",
    "upstream connect error",
    "no healthy upstream",
    "connection refused",
    "cloudflare",
    "nginx",
    "openresty",
    "pingora",
)


def retry_delay(attempt: int, base: float = 0.5, cap: float = 60.0) -> float:
    """Exponential backoff with a small deterministic jitter."""
    value = min(float(cap), max(0.0, float(base)) * (2 ** max(0, int(attempt))))
    return round(value + (0.1 * value), 3)


def describe_exception(exc: BaseException) -> str:
    if isinstance(exc, OracleTimeout):
        return "timeout"
    if isinstance(exc, socket.gaierror):
        return "dns_error"
    if isinstance(exc, (ssl.SSLError, ssl.CertificateError)):
        return "tls_error"
    if isinstance(exc, ConnectionRefusedError):
        return "connection_refused"
    if isinstance(exc, (ConnectionResetError, BrokenPipeError)):
        return "connection_reset"
    if isinstance(exc, OSError):
        return f"os_error: {exc}"
    if isinstance(exc, OracleError):
        return f"protocol_error: {exc}"
    return f"{type(exc).__name__}: {exc}"


def _looks_like_http(text: str) -> bool:
    lowered = (text or "").strip().lower()
    if lowered.startswith("http/"):
        return True
    return any(marker in lowered for marker in _HTTP_FALLBACK_MARKERS)


@dataclass
class TargetHealth:
    target: str
    host: str
    port: int
    tls: bool
    status: str
    classification: str = "unknown"
    attempts: int = 0
    latency_ms: int = 0
    first_line: str = ""
    evidence: list[dict[str, Any]] = field(default_factory=list)
    recommended_backoff_seconds: float = 0.0
    hint: str = ""
    error: str = ""

    @property
    def healthy(self) -> bool:
        return self.status in {"healthy", "degraded"}

    def as_dict(self) -> dict[str, Any]:
        return {
            "ok": self.healthy,
            "target": self.target,
            "host": self.host,
            "port": self.port,
            "tls": self.tls,
            "status": self.status,
            "healthy": self.healthy,
            "classification": self.classification,
            "attempts": self.attempts,
            "latency_ms": self.latency_ms,
            "first_line": self.first_line[:2000],
            "evidence": self.evidence[:10],
            "recommended_backoff_seconds": self.recommended_backoff_seconds,
            "hint": self.hint,
            "error": self.error,
        }


def check_target(
    target: str | ParsedTarget,
    *,
    tls: bool | None = None,
    timeout: float = 5.0,
    attempts: int = 2,
    backoff: float = 0.5,
    send_first: str = '{"cmd":"help"}',
    read_first: bool = True,
) -> TargetHealth:
    """Probe an authorized endpoint and classify health/fallback state.

    ``send_first`` is sent before reading when the service is request-driven.
    Pass ``send_first=""`` for banner-first protocols such as the AES-ECB
    oracle.  No quota-consuming request is ever sent.
    """
    parsed = target if isinstance(target, ParsedTarget) else parse_target(str(target))
    if parsed is None:
        return TargetHealth(
            target=str(target), host="", port=0, tls=False, status="invalid_target",
            hint="Use tcp://host:port, ssl://host:port, or host:port.",
        )
    if tls is not None:
        parsed.tls = bool(tls)
    health = TargetHealth(
        target=parsed.normalized,
        host=parsed.host,
        port=parsed.port,
        tls=parsed.tls,
        status="down",
    )
    total_attempts = max(1, int(attempts))
    for attempt in range(total_attempts):
        health.attempts = attempt + 1
        started = time.monotonic()
        transport: SocketTransport | None = None
        try:
            transport = SocketTransport(
                parsed.host, parsed.port, tls=parsed.tls, timeout=timeout
            ).connect()
            line = b""
            if send_first:
                transport.send_line(str(send_first).encode())
            if read_first or send_first:
                line = transport.recv_line(timeout=timeout)
            text = line.decode("utf-8", "replace").strip()
            health.first_line = text
            health.latency_ms = int((time.monotonic() - started) * 1000)
            if _looks_like_http(text):
                health.status = "fallback_http"
                health.classification = "http_fallback"
                health.hint = (
                    "The port answered with an HTTP/proxy fallback instead of the "
                    "challenge protocol. The instance likely expired, the host was "
                    "banned, or the port is no longer routed to the challenge. "
                    "Back off and request a fresh instance; do not keep reconnecting."
                )
                health.recommended_backoff_seconds = min(
                    300.0, retry_delay(attempt, base=max(2.0, float(backoff)), cap=300.0)
                )
                health.evidence.append({"attempt": attempt + 1, "line": text[:500]})
                return health
            if not text:
                health.status = "degraded"
                health.classification = "empty"
                health.hint = "Connected but the service sent no data; retry with send_first."
            else:
                payload: dict[str, Any] = {}
                try:
                    loaded = json.loads(text)
                    payload = loaded if isinstance(loaded, dict) else {}
                except json.JSONDecodeError:
                    payload = {}
                classification = classify_service_response(
                    text, {"probe": payload} if payload else {}
                )
                health.classification = classification
                if classification in {"json_line", "ecdh_confirmation_oracle", "aes_ecb_oracle"}:
                    health.status = "healthy"
                    health.hint = (
                        "Protocol detected. Use probe_target(send_first=true) or the "
                        "matching technique."
                    )
                else:
                    health.status = "degraded"
                    health.hint = (
                        "Connected and received a line, but it does not look like a "
                        "known JSON protocol. Inspect first_line before spending quota."
                    )
            health.evidence.append({"attempt": attempt + 1, "line": health.first_line[:500]})
            return health
        except BaseException as exc:  # noqa: BLE001 - health check must classify every failure
            if isinstance(exc, (KeyboardInterrupt, SystemExit)):
                raise
            health.error = describe_exception(exc)
            health.latency_ms = int((time.monotonic() - started) * 1000)
            health.evidence.append(
                {"attempt": attempt + 1, "error": health.error, "latency_ms": health.latency_ms}
            )
            if health.error in {"connection_refused", "dns_error", "invalid_target"}:
                health.status = health.error
                health.hint = (
                    "The endpoint is not accepting connections. Verify the instance "
                    "host/port before retrying."
                )
                health.recommended_backoff_seconds = min(
                    300.0, retry_delay(attempt, base=max(2.0, float(backoff)), cap=300.0)
                )
                return health
            if attempt + 1 < total_attempts:
                time.sleep(retry_delay(attempt, base=backoff))
        finally:
            if transport is not None:
                transport.close()
    health.status = "timeout" if "timeout" in health.error else "down"
    health.hint = (
        "No usable opening line. If the service is request-driven, probe with "
        "send_first='{\"cmd\":\"help\"}'."
    )
    health.recommended_backoff_seconds = min(
        300.0, retry_delay(health.attempts - 1, base=max(2.0, float(backoff)), cap=300.0)
    )
    return health
