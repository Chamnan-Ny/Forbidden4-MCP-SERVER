"""Target-scope enforcement for active network tools.

The documented contract for every active web tool is "only test an authorized
target".  This module is the enforcement layer behind that contract: it
compares a caller-supplied URL with the target stored on the challenge and
refuses anything that does not match.

Design notes
------------
* Scope is *host + port* based.  ``http`` and ``https`` on the same host and
  port are treated as equivalent because a challenge may be reachable on
  either after a redirect, and path fuzzing should not be blocked by that.
* Cloud metadata and link-local addresses are always refused, even when the
  challenge target points at one by mistake.  They are never a legitimate CTF
  target and are the classic SSRF pivot.
* Loopback/private targets are allowed only when the challenge target itself
  resolves to loopback/private, or when the caller explicitly opts in.  That
  keeps local CTF instances working without permitting a remote challenge to
  be used as a pivot into the harness host.
"""

from __future__ import annotations

import ipaddress
from dataclasses import dataclass
from urllib.parse import urlparse

from .ecb_oracle import parse_target

# Hosts that must never be contacted by an active tool.
BLOCKED_HOSTS = {
    "metadata",
    "metadata.google.internal",
    "metadata.goog",
    "instance-data",
    "169.254.169.254",
    "fd00:ec2::254",
}

BLOCKED_NETWORKS = (
    ipaddress.ip_network("169.254.0.0/16"),  # link-local + metadata
    ipaddress.ip_network("fe80::/10"),       # IPv6 link-local
    ipaddress.ip_network("100.100.100.200/32"),  # Alibaba metadata
)


class ScopeError(ValueError):
    """Raised when a request falls outside the authorized target scope."""

    def __init__(self, code: str, message: str, hint: str = "") -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.hint = hint

    def as_result(self) -> dict:
        return {
            "ok": False,
            "error": {"code": self.code, "message": self.message, "hint": self.hint},
        }


@dataclass(frozen=True)
class Endpoint:
    host: str
    port: int
    scheme: str

    @property
    def is_default_port(self) -> bool:
        return self.port in (80, 443)

    def key(self) -> tuple[str, int]:
        return (self.host.lower().strip("[]"), int(self.port))

    def describe(self) -> str:
        return f"{self.scheme}://{self.host}:{self.port}"


def endpoint_for(value: str) -> Endpoint | None:
    """Parse a URL or ``host:port`` string into an :class:`Endpoint`."""
    parsed = parse_target(value)
    if parsed is None:
        return None
    return Endpoint(host=parsed.host, port=int(parsed.port), scheme=parsed.scheme)


def _literal_ip(host: str) -> ipaddress.IPv4Address | ipaddress.IPv6Address | None:
    try:
        return ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        return None


def is_loopback(host: str) -> bool:
    name = (host or "").strip().lower().strip("[]")
    if name in {"localhost", "localhost.localdomain", "ip6-localhost"}:
        return True
    address = _literal_ip(name)
    return bool(address and address.is_loopback)


def is_private(host: str) -> bool:
    name = (host or "").strip().lower().strip("[]")
    if is_loopback(name) or name.endswith((".local", ".internal", ".lan")):
        return True
    address = _literal_ip(name)
    if address is None:
        return False
    return bool(
        address.is_private
        or address.is_link_local
        or address.is_reserved
        or address.is_unspecified
    )


def is_blocked(host: str) -> bool:
    """True for metadata/link-local endpoints that are never in scope."""
    name = (host or "").strip().lower().strip("[]")
    if name in BLOCKED_HOSTS:
        return True
    address = _literal_ip(name)
    if address is not None:
        return any(address in network for network in BLOCKED_NETWORKS)
    return False


def _require_web_url(url: str) -> Endpoint:
    raw = (url or "").strip()
    if not raw:
        raise ScopeError("invalid_url", "url is required")
    if "://" not in raw:
        raise ScopeError(
            "invalid_url",
            "url must include a scheme (http:// or https://)",
            "Example: http://127.0.0.1:8000/FUZZ",
        )
    parsed = urlparse(raw)
    if (parsed.scheme or "").lower() not in {"http", "https"}:
        raise ScopeError("invalid_url", "only http:// and https:// URLs are supported")
    if not parsed.hostname:
        raise ScopeError("invalid_url", "url has no host")
    endpoint = endpoint_for(raw)
    if endpoint is None:
        raise ScopeError("invalid_url", f"could not parse a host and port from {raw!r}")
    return endpoint


def enforce(
    challenge_target: str,
    url: str,
    *,
    allow_unlisted: bool = False,
    allow_private: bool = False,
) -> dict:
    """Validate ``url`` against the challenge's authorized target.

    Returns a small metadata dict on success and raises :class:`ScopeError`
    otherwise.  ``allow_unlisted`` is the explicit escape hatch for a challenge
    that lists no HTTP target but where the operator has confirmed scope; it is
    never implied by a normal tool call.
    """
    endpoint = _require_web_url(url)
    if is_blocked(endpoint.host):
        raise ScopeError(
            "blocked_host",
            f"{endpoint.host} is a metadata/link-local address and is never in scope",
        )

    target = endpoint_for(challenge_target) if (challenge_target or "").strip() else None
    if target is None:
        if not allow_unlisted:
            raise ScopeError(
                "out_of_scope",
                f"challenge has no target to authorize {endpoint.describe()}",
                "submit the challenge with an http(s) target, or pass allow_unlisted=true "
                "after confirming the target is in scope",
            )
    else:
        if is_blocked(target.host):
            raise ScopeError("blocked_host", "challenge target is a metadata/link-local address")
        target_private = is_private(target.host)
        if endpoint.key() == target.key():
            pass
        elif endpoint.host.lower().strip("[]") == target.host.lower().strip("[]") and (
            endpoint.is_default_port and target.is_default_port
        ):
            pass
        elif allow_unlisted:
            pass
        else:
            raise ScopeError(
                "out_of_scope",
                f"{endpoint.describe()} is not the authorized target "
                f"({target.describe()})",
                "the URL must match the target stored on the challenge; "
                "re-submit the challenge if the target changed",
            )
        if not target_private:
            # A public target must not be given a loopback/private URL: that
            # would let a remote challenge pivot into the harness host.
            if is_private(endpoint.host) and not allow_private:
                raise ScopeError(
                    "blocked_host",
                    f"{endpoint.host} is private/loopback but the challenge target is public",
                    "pass allow_private=true only for an intentional local harness",
                )

    if is_private(endpoint.host) and not allow_private:
        # Private targets are fine when the challenge itself is private, which
        # was handled above.  Reaching this point means the target is unknown
        # (allow_unlisted) and the caller did not opt in.
        if target is None:
            raise ScopeError(
                "blocked_host",
                f"{endpoint.host} is private/loopback; pass allow_private=true to confirm",
            )

    return {
        "scope": "challenge_target" if target else "unlisted",
        "host": endpoint.host,
        "port": endpoint.port,
        "scheme": endpoint.scheme,
        "authorized_target": challenge_target if target else "",
        "private_target": is_private(endpoint.host),
    }
