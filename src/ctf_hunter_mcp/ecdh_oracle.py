"""Live ECDH confirmation-oracle attack toolkit.

The service under test accepts a point ``P`` and returns a confirmation derived
from ``d * P``.  Two useful behaviours are handled here:

* an invalid-curve point of small prime order ``r`` gives ``d mod r`` when the
  confirmation construction/tag is known;
* a point of order ``r`` gives a divisibility test for ``d`` when the service
  returns ``null`` for the point at infinity.

The module is deliberately stdlib-only.  Small-order points can be generated
with the host ``sage`` binary (or loaded from a JSON cache) so the MCP process
does not need to import SageMath.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import itertools
import json
import os
import shutil
import string
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Iterator

from .ecb_oracle import OracleError, OracleTimeout, ParsedTarget, SocketTransport, parse_target

__all__ = [
    "EcdhAttackResult",
    "EcdhClient",
    "EcdhCurve",
    "TagSearchResult",
    "build_tag_candidates",
    "collect_confirmation_samples",
    "generate_small_order_points",
    "iter_mask_candidates",
    "run_attack",
    "run_tag_search",
    "search_tags_offline",
]


# ---------------------------------------------------------------------------
# curve arithmetic
# ---------------------------------------------------------------------------


def _inv(value: int, p: int) -> int:
    return pow(value % p, -1, p)


def _add(P: tuple[int, int] | None, Q: tuple[int, int] | None, a: int, p: int):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        if y1 % p == 0:
            return None
        slope = (3 * x1 * x1 + a) * _inv(2 * y1, p) % p
    else:
        slope = (y2 - y1) * _inv(x2 - x1, p) % p
    x3 = (slope * slope - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return x3, y3


def _mul(k: int, P: tuple[int, int] | None, a: int, p: int):
    result = None
    addend = P
    while k:
        if k & 1:
            result = _add(result, addend, a, p)
        addend = _add(addend, addend, a, p)
        k >>= 1
    return result


def _int_value(value: Any) -> int:
    if isinstance(value, int):
        return value
    text = str(value).strip()
    if text.lower().startswith("0x"):
        return int(text, 16)
    return int(text, 16)


@dataclass
class EcdhCurve:
    p: int
    a: int
    b: int
    g: tuple[int, int]
    q: int
    n: int
    h: int
    pub: tuple[int, int] | None = None
    raw: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_help(cls, obj: dict[str, Any]) -> "EcdhCurve | None":
        data = dict(obj)
        if "p" not in data:
            for key in ("curve", "params", "ecdh", "desk", "banner"):
                nested = data.get(key)
                if isinstance(nested, dict) and "p" in nested:
                    data.update(nested)
                    break
        try:
            p = _int_value(data.get("p"))
            a = _int_value(data.get("a"))
            b = _int_value(data.get("b") or 0)
            g_raw = data.get("g") or data.get("generator") or []
            if isinstance(g_raw, dict):
                gx, gy = g_raw.get("x"), g_raw.get("y")
            else:
                gx, gy = g_raw[0], g_raw[1]
            g = (_int_value(gx), _int_value(gy))
            q = _int_value(data.get("q"))
            n = _int_value(data.get("n") or q)
            h = int(data.get("h") or 1)
            pub = None
            if data.get("pub"):
                pub_raw = data["pub"]
                if isinstance(pub_raw, dict):
                    pub = (_int_value(pub_raw.get("x")), _int_value(pub_raw.get("y")))
                else:
                    pub = (_int_value(pub_raw[0]), _int_value(pub_raw[1]))
            return cls(p=p, a=a, b=b, g=g, q=q, n=n, h=h, pub=pub, raw=dict(obj))
        except (TypeError, ValueError, IndexError, KeyError):
            return None

    def contains(self, x: int, y: int) -> bool:
        return (y * y - (x * x * x + self.a * x + self.b)) % self.p == 0

    @property
    def field_bytes(self) -> int:
        return max(1, (self.p.bit_length() + 7) // 8)


# ---------------------------------------------------------------------------
# service client
# ---------------------------------------------------------------------------


class EcdhClient:
    """Line-delimited JSON client with response caching and a query counter."""

    def __init__(self, target: ParsedTarget, timeout: float = 10.0):
        self.target = target
        self.timeout = max(2.0, float(timeout))
        self.transport: SocketTransport | None = None
        self.nonce = ""
        self.help: dict[str, Any] = {}
        self.queries = 0
        self._cache: dict[tuple[int, int], dict[str, Any]] = {}
        self.transcript: list[dict[str, Any]] = []

    def connect(self) -> "EcdhClient":
        self.transport = SocketTransport(
            self.target.host, self.target.port, tls=self.target.tls, timeout=self.timeout
        ).connect()
        return self

    def close(self) -> None:
        if self.transport is not None:
            self.transport.close()
        self.transport = None

    def request(self, obj: dict[str, Any]) -> dict[str, Any]:
        if self.transport is None:
            raise OracleError("not connected")
        self.transport.send_line(json.dumps(obj, separators=(",", ":")).encode())
        line = self.transport.recv_line(timeout=self.timeout)
        text = line.decode("utf-8", "replace").strip()
        if text.upper().startswith("HTTP/"):
            raise OracleError(f"endpoint returned HTTP fallback: {text[:160]}")
        try:
            value = json.loads(text)
        except json.JSONDecodeError as exc:
            raise OracleError(f"non-JSON response: {text[:240]}") from exc
        if not isinstance(value, dict):
            raise OracleError(f"unexpected response: {text[:240]}")
        self.transcript.append({"request": obj, "response": value})
        return value

    @staticmethod
    def _has_curve(obj: dict[str, Any]) -> bool:
        if obj.get("p"):
            return True
        for key in ("curve", "params", "ecdh", "desk"):
            nested = obj.get(key)
            if isinstance(nested, dict) and nested.get("p"):
                return True
        return False

    def read_help(self) -> dict[str, Any]:
        self.help = self.request({"cmd": "help"})
        if not self._has_curve(self.help):
            # Some desks require a bare "help" string or nest the curve.
            for payload in ("help", {"cmd": "status"}):
                if isinstance(payload, str):
                    if self.transport is None:
                        break
                    self.transport.send_line(payload.encode())
                    line = self.transport.recv_line(timeout=self.timeout)
                    try:
                        value = json.loads(line.decode("utf-8", "replace"))
                    except json.JSONDecodeError:
                        continue
                    if isinstance(value, dict):
                        self.help = value
                        self.transcript.append({"request": payload, "response": value})
                        if self._has_curve(value):
                            break
        if not self._has_curve(self.help):
            raise OracleError("help response has no curve parameters")
        self.nonce = str(
            self.help.get("first_nonce")
            or self.help.get("nonce")
            or self.help.get("next_nonce")
            or ""
        )
        return self.help

    def order(self, x: int, y: int) -> dict[str, Any]:
        key = (int(x), int(y))
        if key in self._cache:
            return self._cache[key]
        response = self.request(
            {
                "cmd": "order",
                "x": format(int(x), "x"),
                "y": format(int(y), "x"),
                "nonce": self.nonce,
            }
        )
        self.queries += 1
        if response.get("next_nonce"):
            self.nonce = str(response["next_nonce"])
        self._cache[key] = response
        return response

    def settle(self, d: int) -> dict[str, Any]:
        return self.request({"cmd": "settle", "d": format(int(d), "x")})

    def confirm_for(self, point: tuple[int, int]) -> str | None:
        response = self.order(point[0], point[1])
        if response.get("ok") is False:
            raise OracleError(str(response.get("error") or response))
        value = response.get("confirm")
        return str(value) if value else None


# ---------------------------------------------------------------------------
# small-order point factory
# ---------------------------------------------------------------------------


_PRIMES = [
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
    71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139,
    149, 151, 157, 163, 167, 173,
]

_SAGE_SCRIPT = r"""
import json, random, sys
from sage.all import *
p = int(sys.argv[1], 16)
a = int(sys.argv[2], 16)
primes = json.loads(sys.argv[3])
attempts = int(sys.argv[4])
F = GF(p)
out = []
for r in primes:
    found = False
    for _ in range(attempts):
        b = random.randint(1, 1000000)
        try:
            E = EllipticCurve(F, [a, b])
            N = E.order()
        except Exception:
            continue
        if N % r:
            continue
        try:
            P = E.random_point() * (N // r)
            if P.order() == r:
                out.append({"r": int(r), "b": int(b), "x": int(P[0]), "y": int(P[1])})
                found = True
                break
        except Exception:
            continue
    if not found:
        out.append({"r": int(r), "error": "not found"})
print(json.dumps(out))
"""


def _sage_path() -> str | None:
    return shutil.which("sage") or shutil.which("sage.exe")


def generate_small_order_points(
    curve: EcdhCurve,
    *,
    primes: Iterable[int] = _PRIMES,
    cache_path: str | Path | None = None,
    timeout: float = 300.0,
    attempts: int = 1500,
) -> list[dict[str, Any]]:
    """Return points of exact small prime order on curves sharing ``a``."""
    wanted = [int(p) for p in primes]
    if cache_path:
        path = Path(cache_path)
        if path.is_file():
            try:
                cached = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(cached, list) and cached:
                    return cached
            except (OSError, ValueError):
                pass
    sage = _sage_path()
    if not sage:
        raise OracleError("SageMath is required to build small-order points (sage not found)")
    fd, script_path = tempfile.mkstemp(prefix="ecdh_points_", suffix=".sage")
    os.close(fd)
    try:
        Path(script_path).write_text(_SAGE_SCRIPT, encoding="utf-8")
        proc = subprocess.run(
            [
                sage,
                script_path,
                format(curve.p, "x"),
                format(curve.a, "x"),
                json.dumps(wanted),
                str(attempts),
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    finally:
        try:
            os.unlink(script_path)
        except OSError:
            pass
    if proc.returncode != 0:
        raise OracleError(f"point generation failed: {(proc.stderr or proc.stdout)[-800:]}")
    try:
        values = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise OracleError(f"point generation returned invalid JSON: {proc.stdout[-400:]}") from exc
    points = [item for item in values if item.get("x") is not None and item.get("y") is not None]
    points.sort(key=lambda item: int(item["r"]))
    if cache_path and points:
        try:
            Path(cache_path).parent.mkdir(parents=True, exist_ok=True)
            Path(cache_path).write_text(json.dumps(points, indent=2), encoding="utf-8")
        except OSError:
            pass
    return points


# ---------------------------------------------------------------------------
# confirmation constructions and tag candidates
# ---------------------------------------------------------------------------

_EXTRA_WORDS = (
    "", "AICA", "aica", "tag", "Tag", "TAG", "confirm", "confirmation",
    "shared point", "shared_point", "ECDH", "ecdh", "off-menu", "off_menu",
    "offmenu", "clearing desk", "clearing_desk", "desk", "settle", "static key",
    "static_key", "invalid curve", "invalid_curve", "null", "order", "secret",
    "AICA{off-menu}", "AICA{off_menu}", "AICA{offmenu}",
)


def _as_bytes(value: Any) -> set[bytes]:
    out: set[bytes] = set()
    if value is None:
        return out
    if isinstance(value, bool):
        return out
    if isinstance(value, int):
        for text in (str(value), format(value, "x"), format(value, "X")):
            out.add(text.encode())
        for length in (4, 8, 16, 20, 21, 24, 32):
            try:
                out.add(value.to_bytes(length, "big"))
                out.add(value.to_bytes(length, "little"))
            except OverflowError:
                pass
        return out
    if isinstance(value, (list, tuple)):
        for item in value:
            out |= _as_bytes(item)
        return out
    if isinstance(value, dict):
        for key, item in value.items():
            out |= _as_bytes(key)
            out |= _as_bytes(item)
        return out
    text = str(value)
    out.add(text.encode())
    out.add(text.lower().encode())
    out.add(text.upper().encode())
    out.add((text + "\n").encode())
    out.add((text + "\0").encode())
    try:
        out.add(bytes.fromhex(text))
    except ValueError:
        pass
    out.add(hashlib.sha256(text.encode()).digest())
    out.add(hashlib.sha256(text.encode()).hexdigest().encode())
    return out


def build_tag_candidates(
    help_obj: dict[str, Any],
    target: ParsedTarget | None = None,
    *,
    words: Iterable[str] | None = None,
) -> list[bytes]:
    """Build fixed/derived tag candidates from the service's own metadata."""
    raw: set[bytes] = {word.encode() for word in _EXTRA_WORDS}
    for key in (
        "desk", "scheme", "confirm", "session", "first_nonce", "nonce",
        "p", "a", "b", "g", "n", "q", "h", "pub", "banner", "name",
    ):
        value = help_obj.get(key)
        if isinstance(value, (list, tuple, dict)):
            raw |= _as_bytes(value)
        else:
            raw |= _as_bytes(value)
    if target:
        raw.add(target.host.encode())
        raw.add(target.normalized.encode())
        instance = target.host.split(".", 1)[0]
        raw.add(instance.encode())
        raw.add(instance.split("-")[-1].encode())
    seed_parts = []
    for key in ("desk", "scheme", "confirm"):
        if help_obj.get(key):
            seed_parts.append(str(help_obj[key]))
    if seed_parts:
        for sep in ("", "|", ":", "\n"):
            text = sep.join(seed_parts).encode()
            raw.add(hashlib.sha256(text).digest())
            raw.add(hashlib.sha256(text).hexdigest().encode())
    for word in words or ():
        text = str(word)
        raw.add(text.encode())
        raw.add(text.lower().encode())
        raw.add(text.upper().encode())
    return sorted(raw, key=lambda item: (len(item), item))


def _message_suffixes(x: int, y: int, field_bytes: int = 20) -> list[bytes]:
    """Precompute the likely ``x || y`` layouts for one shared point.

    Tag search is a hot loop: each extra layout multiplies the hash count.
    The list is deliberately limited to fixed-width big/little-endian
    encodings, the common separators, and two textual layouts.
    """
    lengths = sorted({max(1, field_bytes), 20, 24, 32})
    suffixes: list[bytes] = []
    seen: set[bytes] = set()

    def add(value: bytes) -> None:
        if value not in seen:
            seen.add(value)
            suffixes.append(value)

    def encodings(value: int) -> list[bytes]:
        out: list[bytes] = []
        for length in lengths:
            try:
                out.append(value.to_bytes(length, "big"))
            except OverflowError:
                pass
        try:
            out.append(value.to_bytes(max(1, field_bytes), "little"))
        except OverflowError:
            pass
        return out

    xs = encodings(x)
    ys = encodings(y)
    for xb in xs:
        for yb in ys:
            add(xb + yb)
            add(yb + xb)
    for xb in xs[:2]:
        for yb in ys[:2]:
            for sep in (b":", b"|", b","):
                add(xb + sep + yb)
                add(yb + sep + xb)
    add(f"{x:x}{y:x}".encode())
    add(f"{x},{y}".encode())
    add(json.dumps([x, y], separators=(",", ":")).encode())
    return suffixes


def _confirm_text(value: Any) -> str:
    return str(value or "").strip().lower().removeprefix("0x")


def _tag_matches_suffixes(
    tag: bytes,
    confirm: str,
    suffixes: list[bytes],
    *,
    allow_hmac: bool = False,
) -> bool:
    target = _confirm_text(confirm)
    if not target:
        return False
    for suffix in suffixes:
        if hashlib.sha256(tag + suffix).hexdigest() == target:
            return True
        if hashlib.sha256(suffix + tag).hexdigest() == target:
            return True
        if allow_hmac:
            if hmac.new(tag, suffix, hashlib.sha256).hexdigest() == target:
                return True
            if hmac.new(suffix, tag, hashlib.sha256).hexdigest() == target:
                return True
    return False


def _confirmation_matches(tag: bytes, confirm: str, point: tuple[int, int], field_bytes: int = 20) -> bool:
    return _tag_matches_suffixes(
        tag,
        confirm,
        _message_suffixes(point[0], point[1], field_bytes),
        allow_hmac=True,
    )


@dataclass
class ConfirmationSample:
    r: int
    point: tuple[int, int]
    confirm: str
    suffixes_by_k: dict[int, list[bytes]] = field(default_factory=dict)

    def suffixes(self, k: int, curve: EcdhCurve) -> list[bytes]:
        if k not in self.suffixes_by_k:
            shared = _mul(k, self.point, curve.a, curve.p)
            self.suffixes_by_k[k] = (
                [] if shared is None else _message_suffixes(shared[0], shared[1], curve.field_bytes)
            )
        return self.suffixes_by_k[k]

    def matching_k(
        self, tag: bytes, curve: EcdhCurve, *, allow_hmac: bool = False
    ) -> int | None:
        """Return the scalar ``k`` whose shared point produced this confirmation."""
        for k in range(1, self.r):
            if _tag_matches_suffixes(
                tag, self.confirm, self.suffixes(k, curve), allow_hmac=allow_hmac
            ):
                return k
        return None

    def matches(self, tag: bytes, curve: EcdhCurve, *, allow_hmac: bool = False) -> bool:
        return self.matching_k(tag, curve, allow_hmac=allow_hmac) is not None


def _order2_point(x: int, curve: EcdhCurve) -> tuple[int, int] | None:
    """Return ``(x, 0)`` on a curve with the same ``a`` if it is well-formed."""
    b_prime = (-pow(x, 3, curve.p) - curve.a * x) % curve.p
    discriminant = (4 * pow(curve.a, 3, curve.p) + 27 * pow(b_prime, 2, curve.p)) % curve.p
    if discriminant == 0:
        return None
    if curve.contains(x, 0):
        return (x, 0)
    # (x, 0) belongs to the invalid curve b' = -x^3 - a*x, not to ``curve``.
    if (0 * 0 - (pow(x, 3, curve.p) + curve.a * x + b_prime)) % curve.p == 0:
        return (x, 0)
    return None


def collect_confirmation_samples(
    client: EcdhClient,
    curve: EcdhCurve,
    *,
    count: int = 2,
    max_order2: int = 32,
    points: Iterable[dict[str, Any]] | None = None,
) -> list[ConfirmationSample]:
    """Collect ``(point, confirm)`` samples without assuming ``d`` parity."""
    samples: list[ConfirmationSample] = []
    for x in range(2, 2 + max(1, int(max_order2))):
        if len(samples) >= count:
            break
        point = _order2_point(x, curve)
        if point is None:
            continue
        try:
            response = client.order(point[0], point[1])
        except OracleError:
            continue
        if response.get("ok") is False:
            continue
        confirm = response.get("confirm")
        if not confirm:
            # A null order-2 point proves d is even. Every order-2 point maps
            # to infinity, so stop spending handshakes and switch to odd order.
            break
        samples.append(ConfirmationSample(2, point, str(confirm)))
    if len(samples) >= count:
        return samples
    # d was even (all order-2 points map to infinity) or the service rejected
    # them.  Fall back to pre-generated odd-order points if available.
    for item in list(points or [])[: max(0, count * 2)]:
        try:
            r = int(item["r"])
            point = (int(item["x"]), int(item["y"]))
        except (KeyError, TypeError, ValueError):
            continue
        if r < 3 or len(samples) >= count:
            continue
        try:
            confirm = client.confirm_for(point)
        except OracleError:
            continue
        if confirm:
            samples.append(ConfirmationSample(r, point, confirm))
    return samples


def search_tags_offline(
    samples: Iterable[ConfirmationSample],
    curve: EcdhCurve,
    candidates: Iterable[bytes],
    *,
    max_seconds: float = 120.0,
    allow_hmac: bool = False,
) -> TagSearchResult:
    """Search candidate tags against collected confirmations."""
    started = time.monotonic()
    sample_list = list(samples)
    tested = 0
    for tag in candidates:
        tested += 1
        if tested % 2048 == 0 and time.monotonic() - started > max_seconds:
            break
        if not sample_list:
            break
        if all(sample.matches(tag, curve, allow_hmac=allow_hmac) for sample in sample_list):
            return TagSearchResult(
                found=True,
                tag=tag,
                tested=tested,
                samples=len(sample_list),
                elapsed_seconds=round(time.monotonic() - started, 3),
            )
    return TagSearchResult(
        found=False,
        tag=b"",
        tested=tested,
        samples=len(sample_list),
        elapsed_seconds=round(time.monotonic() - started, 3),
    )


@dataclass
class TagSearchResult:
    found: bool
    tag: bytes
    tested: int
    samples: int
    elapsed_seconds: float = 0.0

    def as_dict(self) -> dict[str, Any]:
        return {
            "found": self.found,
            "tag_hex": self.tag.hex() if self.found else "",
            "tag_text": self.tag.decode("utf-8", "replace") if self.found else "",
            "tag_len": len(self.tag) if self.found else 0,
            "candidates_tested": self.tested,
            "samples": self.samples,
            "elapsed_seconds": self.elapsed_seconds,
        }


_MASK_SETS = {
    "l": string.ascii_lowercase,
    "u": string.ascii_uppercase,
    "d": string.digits,
    "h": string.hexdigits.lower()[:16],
    "s": "!@#$%^&*()-_=+[]{};:,.<>/?",
    "a": string.ascii_letters + string.digits,
    "p": string.printable[:-6],
    "?": "?",
}


def iter_mask_candidates(mask: str, *, limit: int = 2_000_000) -> Iterator[bytes]:
    """Expand a hashcat-style mask (``?l``, ``?u``, ``?d``, ``?s``, ``?a``)."""
    parts: list[str] = []
    index = 0
    while index < len(mask):
        char = mask[index]
        if char == "?" and index + 1 < len(mask):
            code = mask[index + 1]
            charset = _MASK_SETS.get(code)
            if charset is None:
                parts.append("?" + code)
            else:
                parts.append(charset)
            index += 2
            continue
        parts.append(char)
        index += 1
    total = 1
    for part in parts:
        total *= max(1, len(part))
        if total > limit:
            return
    for combination in itertools.product(*parts):
        yield "".join(combination).encode()


def _wordlist_candidates(path: str | Path, *, limit: int = 2_000_000) -> Iterator[bytes]:
    seen = 0
    try:
        with Path(path).open("r", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                value = line.rstrip("\r\n")
                if not value:
                    continue
                yield value.encode()
                seen += 1
                if seen >= limit:
                    return
    except OSError as exc:
        raise OracleError(f"cannot read wordlist {path}: {exc}") from exc


# ---------------------------------------------------------------------------
# CRT and attack
# ---------------------------------------------------------------------------


def _crt(residues: list[tuple[int, int]]) -> tuple[int, int]:
    value, modulus = 0, 1
    for residue, prime in residues:
        k = ((residue - value) % prime) * pow(modulus, -1, prime) % prime
        value += modulus * k
        modulus *= prime
        value %= modulus
    return value, modulus


@dataclass
class EcdhAttackResult:
    ok: bool
    status: str
    summary: str
    flag: str = ""
    tag_hex: str = ""
    d: int = 0
    residues: list[dict[str, Any]] = field(default_factory=list)
    null_primes: list[int] = field(default_factory=list)
    settle_response: dict[str, Any] = field(default_factory=dict)
    queries_used: int = 0
    tag_search: dict[str, Any] = field(default_factory=dict)
    output: str = ""

    def as_dict(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "status": self.status,
            "summary": self.summary,
            "flag": self.flag,
            "tag_hex": self.tag_hex,
            "d": format(self.d, "x") if self.d else "",
            "residues": self.residues,
            "null_primes": self.null_primes,
            "queries_used": self.queries_used,
            "tag_search": self.tag_search,
            "settle_response": self.settle_response,
            "output": self.output[-8000:],
        }


def _tag_candidates_from_inputs(
    help_obj: dict[str, Any],
    target: ParsedTarget,
    *,
    words: Iterable[str] | None = None,
    wordlist_path: str | Path | None = None,
    masks: Iterable[str] | None = None,
    mask_limit: int = 2_000_000,
) -> Iterator[bytes]:
    seen: set[bytes] = set()

    def unique(values: Iterable[bytes]) -> Iterator[bytes]:
        for value in values:
            if value in seen:
                continue
            seen.add(value)
            yield value

    yield from unique(build_tag_candidates(help_obj, target, words=words))
    if wordlist_path:
        yield from unique(_wordlist_candidates(wordlist_path, limit=mask_limit))
    for mask in masks or ():
        yield from unique(iter_mask_candidates(mask, limit=mask_limit))


def run_tag_search(
    target: str | ParsedTarget,
    *,
    words: Iterable[str] | None = None,
    wordlist_path: str | Path | None = None,
    masks: Iterable[str] | None = None,
    points_path: str | Path | None = None,
    sample_count: int = 2,
    max_order2: int = 12,
    max_seconds: float = 120.0,
    timeout: float = 20.0,
    prime_limit: int = 31,
) -> dict[str, Any]:
    """Recover a fixed confirmation tag from a live ECDH desk.

    The desk is probed with order-2 points on invalid curves.  If ``d`` is odd
    every such point produces a confirmation, which is a known plaintext for
    the tag search.  If ``d`` is even the points map to infinity; the function
    then falls back to small odd-order points (generated with Sage).
    """
    parsed = target if isinstance(target, ParsedTarget) else parse_target(str(target))
    if parsed is None:
        return {"ok": False, "error": f"could not parse target: {target!r}"}
    client = EcdhClient(parsed, timeout=timeout).connect()
    started = time.monotonic()
    try:
        help_obj = client.read_help()
        curve = EcdhCurve.from_help(help_obj)
        if curve is None:
            return {"ok": False, "error": "help response has no usable curve", "help": help_obj}
        points: list[dict[str, Any]] = []
        if points_path:
            try:
                points = json.loads(Path(points_path).read_text(encoding="utf-8"))
            except (OSError, ValueError):
                points = []
        samples = collect_confirmation_samples(
            client, curve, count=sample_count, max_order2=max_order2, points=[]
        )
        if len(samples) < sample_count and _sage_path():
            if not points:
                try:
                    points = generate_small_order_points(
                        curve,
                        primes=[p for p in _PRIMES if p <= max(3, int(prime_limit))],
                        cache_path=points_path,
                        timeout=min(120.0, max(15.0, max_seconds)),
                    )
                except OracleError:
                    points = []
            if points:
                samples = collect_confirmation_samples(
                    client, curve, count=sample_count, max_order2=max_order2, points=points
                )
        if not samples:
            return {
                "ok": False,
                "error": "no non-null confirmations could be collected",
                "queries_used": client.queries,
                "hint": "d may be divisible by every sampled order; retry or use more points",
            }
        candidates = _tag_candidates_from_inputs(
            help_obj,
            parsed,
            words=words,
            wordlist_path=wordlist_path,
            masks=masks,
        )
        result = search_tags_offline(
            samples,
            curve,
            candidates,
            max_seconds=max(5.0, float(max_seconds) - (time.monotonic() - started)),
        )
        payload = result.as_dict()
        hashcat_lines: list[str] = []
        for sample in samples:
            if sample.r != 2:
                continue
            x, y = sample.point
            salt = (x.to_bytes(24, "big") + y.to_bytes(24, "big")).hex()
            hashcat_lines.append(f"{_confirm_text(sample.confirm)}:{salt}")
        payload.update(
            {
                "ok": result.found,
                "queries_used": client.queries,
                "hashcat": (
                    {
                        "mode": 1410,
                        "mode_name": "sha256($pass.$salt)",
                        "hash_file_lines": hashcat_lines[:8],
                        "encoding": "tag || 24-byte big-endian x || 24-byte big-endian y",
                        "command": "hashcat -m 1410 tag_hashes.txt wordlist.txt",
                    }
                    if hashcat_lines
                    else {}
                ),
                "samples_detail": [
                    {"r": sample.r, "point": list(sample.point), "confirm": sample.confirm}
                    for sample in samples
                ],
                "hint": (
                    ""
                    if result.found
                    else "Tag not in the candidate set. Try a wordlist, a mask, or a "
                    "different coordinate encoding; the confirmation may be HMAC-based."
                ),
            }
        )
        return payload
    finally:
        client.close()


def run_attack(
    target: str | ParsedTarget,
    *,
    points_path: str | Path | None = None,
    tag_hex: str = "",
    tag_candidates: Iterable[bytes] | None = None,
    words: Iterable[str] | None = None,
    wordlist_path: str | Path | None = None,
    masks: Iterable[str] | None = None,
    tag_search_seconds: float = 60.0,
    timeout: float = 300.0,
    point_timeout: float = 240.0,
    prime_limit: int = 173,
    max_queries: int = 40,
    sample_count: int = 2,
) -> EcdhAttackResult:
    parsed = target if isinstance(target, ParsedTarget) else parse_target(str(target))
    if parsed is None:
        return EcdhAttackResult(False, "failed", f"Could not parse target: {target!r}")
    client = EcdhClient(parsed, timeout=min(30.0, max(5.0, timeout / 10))).connect()
    started = time.monotonic()
    try:
        help_obj = client.read_help()
        curve = EcdhCurve.from_help(help_obj)
        if curve is None:
            return EcdhAttackResult(False, "failed", "No usable ECDH curve in help")

        points: list[dict[str, Any]] = []
        if points_path:
            try:
                points = json.loads(Path(points_path).read_text(encoding="utf-8"))
            except (OSError, ValueError):
                points = []
        if not points:
            primes = [p for p in _PRIMES if p <= int(prime_limit)]
            try:
                points = generate_small_order_points(
                    curve,
                    primes=primes,
                    cache_path=Path(points_path) if points_path else None,
                    timeout=point_timeout,
                )
            except OracleError as exc:
                return EcdhAttackResult(False, "failed", str(exc))
        points = [p for p in points if p.get("x") is not None and p.get("y") is not None]
        if not points:
            return EcdhAttackResult(False, "failed", "No small-order points were generated")

        tag_bytes = bytes.fromhex(tag_hex) if tag_hex else b""
        tag_info: dict[str, Any] = {"found": bool(tag_bytes)}
        tag_samples: list[ConfirmationSample] = []
        if not tag_bytes:
            samples = collect_confirmation_samples(
                client,
                curve,
                count=sample_count,
                max_order2=min(8, max(4, max_queries // 5)),
                points=points,
            )
            if samples:
                candidate_iter = (
                    tag_candidates
                    if tag_candidates is not None
                    else _tag_candidates_from_inputs(
                        help_obj,
                        parsed,
                        words=words,
                        wordlist_path=wordlist_path,
                        masks=masks,
                    )
                )
                found = search_tags_offline(
                    samples,
                    curve,
                    candidate_iter,
                    max_seconds=max(5.0, min(tag_search_seconds, timeout / 2)),
                )
                tag_info = {**found.as_dict(), "samples_detail": [
                    {"r": sample.r, "point": list(sample.point)} for sample in samples
                ]}
                if found.found:
                    tag_bytes = found.tag
                    tag_samples = samples
            else:
                tag_info = {"found": False, "reason": "no non-null confirmations"}

        residues: list[dict[str, Any]] = []
        null_primes: list[int] = []
        seen_primes: set[int] = set()
        modulus = 1
        needed_bits = curve.q.bit_length()
        for sample in tag_samples:
            if not tag_bytes:
                break
            if sample.r in seen_primes:
                continue
            k = sample.matching_k(tag_bytes, curve)
            if k is not None:
                residues.append({"r": sample.r, "residue": k, "method": "confirmation"})
                null_primes = [r for r in null_primes if r != sample.r]
                seen_primes.add(sample.r)
                modulus *= sample.r
        for item in points:
            if client.queries >= max_queries:
                break
            if modulus.bit_length() >= needed_bits:
                break
            if time.monotonic() - started > timeout:
                break
            try:
                r = int(item["r"])
                point = (int(item["x"]), int(item["y"]))
            except (KeyError, TypeError, ValueError):
                continue
            if r in seen_primes:
                continue
            response = client.order(point[0], point[1])
            if response.get("ok") is False:
                continue
            confirm = response.get("confirm")
            if not confirm:
                null_primes.append(r)
                residues.append({"r": r, "residue": 0, "method": "null"})
                seen_primes.add(r)
                modulus *= r
                continue
            if not tag_bytes:
                continue
            sample = ConfirmationSample(r, point, str(confirm))
            found_k = sample.matching_k(tag_bytes, curve)
            if found_k is not None:
                residues.append({"r": r, "residue": found_k, "method": "confirmation"})
                seen_primes.add(r)
                modulus *= r

        if tag_bytes and modulus.bit_length() >= needed_bits:
            value, _ = _crt([(int(x["residue"]), int(x["r"])) for x in residues])
            d = value % curve.q
            settle = client.settle(d)
            flag = str(settle.get("flag") or settle.get("secret") or "")
            ok = bool(settle.get("settled") or settle.get("accepted") or flag)
            return EcdhAttackResult(
                ok,
                "ok" if ok else "no_signal",
                "Recovered d via tagged invalid-curve CRT" if ok else "CRT candidate rejected by settle",
                flag=flag,
                tag_hex=tag_bytes.hex(),
                d=d,
                residues=residues,
                null_primes=null_primes,
                settle_response=settle,
                queries_used=client.queries,
                tag_search=tag_info,
                output=json.dumps({"help": help_obj, "points": len(points)}),
            )

        # An order-2 point that returned null proves 2 | d. Include that factor
        # in the smooth-key product even though it is not in the point cache.
        if any(
            y == 0
            and isinstance(response, dict)
            and response.get("ok") is not False
            and not response.get("confirm")
            for (x, y), response in client._cache.items()
        ):
            if 2 not in null_primes:
                null_primes.append(2)
                residues.append({"r": 2, "residue": 0, "method": "null"})
        product = 1
        for r in null_primes:
            product *= r
        if product.bit_length() >= needed_bits:
            d = product % curve.q
            settle = client.settle(d)
            flag = str(settle.get("flag") or settle.get("secret") or "")
            ok = bool(settle.get("settled") or settle.get("accepted") or flag)
            return EcdhAttackResult(
                ok,
                "ok" if ok else "no_signal",
                "Recovered a smooth static key from null results" if ok else "Null-divisibility product rejected by settle",
                flag=flag,
                d=d,
                residues=residues,
                null_primes=null_primes,
                settle_response=settle,
                queries_used=client.queries,
                tag_search=tag_info,
                output=json.dumps({"help": help_obj, "points": len(points)}),
            )
        return EcdhAttackResult(
            False,
            "no_signal",
            "No confirmation tag matched and the null-divisibility product is too small for the key",
            tag_hex=tag_bytes.hex(),
            residues=residues,
            null_primes=null_primes,
            queries_used=client.queries,
            tag_search=tag_info,
            output=json.dumps(
                {
                    "help": help_obj,
                    "points": len(points),
                    "null_bits": product.bit_length(),
                    "q_bits": needed_bits,
                    "queries": client.queries,
                }
            ),
        )
    finally:
        client.close()


# ---------------------------------------------------------------------------
# CLI: usable from a skill subprocess and `python -m`
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ECDH confirmation-oracle attack")
    parser.add_argument("target", help="tcp://host:port or ssl://host:port")
    parser.add_argument("--points", default="", help="small-order point cache JSON")
    parser.add_argument("--tag-hex", default="", help="known confirmation tag (hex)")
    parser.add_argument("--words", default="", help="comma-separated tag candidates")
    parser.add_argument("--wordlist", default="", help="tag wordlist path")
    parser.add_argument("--mask", action="append", default=[], help="hashcat-style tag mask")
    parser.add_argument("--tag-only", action="store_true", help="search for the tag only")
    parser.add_argument("--max-queries", type=int, default=40)
    parser.add_argument("--prime-limit", type=int, default=173)
    parser.add_argument("--timeout", type=float, default=300.0)
    parser.add_argument("--tag-seconds", type=float, default=60.0)
    parser.add_argument("--json", action="store_true", help="print one JSON object")
    args = parser.parse_args(argv)
    words = [item.strip() for item in args.words.split(",") if item.strip()]
    if args.tag_only:
        result = run_tag_search(
            args.target,
            words=words,
            wordlist_path=args.wordlist or None,
            masks=args.mask or None,
            points_path=args.points or None,
            max_seconds=args.tag_seconds,
            timeout=min(60.0, max(5.0, args.timeout)),
            prime_limit=args.prime_limit,
        )
    else:
        result = run_attack(
            args.target,
            points_path=args.points or None,
            tag_hex=args.tag_hex,
            words=words,
            wordlist_path=args.wordlist or None,
            masks=args.mask or None,
            tag_search_seconds=args.tag_seconds,
            timeout=args.timeout,
            prime_limit=args.prime_limit,
            max_queries=args.max_queries,
        ).as_dict()
    print(json.dumps(result, ensure_ascii=False, indent=None if args.json else 2))
    return 0 if result.get("ok") or result.get("found") else 1


if __name__ == "__main__":  # pragma: no cover - exercised through the CLI
    sys.exit(main())
