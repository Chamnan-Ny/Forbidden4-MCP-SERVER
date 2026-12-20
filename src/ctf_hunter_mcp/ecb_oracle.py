"""Reusable AES-ECB prefix-oracle attack toolkit.

The service under test performs the encryption; this module only drives the
equality oracle.  It is deliberately dependency-free (stdlib only) so it can
run inside the MCP server process, in a skill subprocess, or inside the Docker
solver.

Typical service shape::

    banner: {"cipher": "AES-128-ECB",
             "filed_as": "ECB(your note || the standing order)",
             "budget": 28672, "max_note": 512,
             "rate_limit": {"burst": 512, "refill_per_second": 20.0,
                            "charged": "per 16-byte block of your note"},
             "first_nonce": "...",
             "counter_note": {"request": "{\"cmd\":\"file\",\"note\":\"<hex>\",\"nonce\":\"<hex>\"}"}}

Attack outline:

* choose ``L = (block - 1 - i) % block`` so ``secret[i]`` is the last byte of
  a block whose other 15 bytes are already known;
* fetch that block's ciphertext with one short note (the "target");
* put ``max_note // block`` candidate blocks ``known15 || guess`` in one note
  and compare each returned block with the target;
* if the request metering is per connection, open several connections and
  split the candidate alphabet across them.
"""

from __future__ import annotations

import json
import math
import re
import socket
import ssl
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Sequence

__all__ = [
    "CostModel",
    "JsonLineOracle",
    "OracleAdapter",
    "OracleError",
    "OracleTimeout",
    "ParsedTarget",
    "RecoveryResult",
    "SocketTransport",
    "adapter_from_banner",
    "detect_block_size",
    "estimate_attack",
    "estimate_secret_length",
    "parse_banner",
    "parse_target",
    "probe_endpoint",
    "recover_parallel",
    "strip_pkcs7",
]

_HEX_RE = re.compile(r"^[0-9a-fA-F]+$")
_CT_KEYS = ("ct", "ciphertext", "cipher", "sealed", "result", "data", "out", "output", "enc")
_NONCE_KEYS = ("next_nonce", "nonce", "nextnonce", "next")


class OracleError(RuntimeError):
    """The oracle spoke a protocol we could not drive."""


class OracleTimeout(RuntimeError):
    """The attack hit its wall-clock deadline (partial recovery is attached)."""

    def __init__(self, message: str, partial: bytes = b"", recovered: int = 0):
        super().__init__(message)
        self.partial = partial
        self.recovered = recovered


# --------------------------------------------------------------------------- #
# target parsing
# --------------------------------------------------------------------------- #


@dataclass
class ParsedTarget:
    host: str
    port: int
    tls: bool
    scheme: str
    raw: str

    @property
    def normalized(self) -> str:
        return f"{'ssl' if self.tls else 'tcp'}://{self.host}:{self.port}"


_NC_RE = re.compile(
    r"^(?:ncat|nc|netcat|socat)\s+(?:-\S+\s+)*([^\s]+)\s+(\d{1,5})\s*$",
    re.I,
)


def parse_target(value: str, default_port: int = 0) -> ParsedTarget | None:
    """Parse ``ncat --ssl host port``, ``tcp://host:port``, ``host:port``, URLs."""
    raw = (value or "").strip()
    if not raw:
        return None
    # "ncat --ssl host 1337" / "nc -v host 1337"
    match = _NC_RE.match(raw)
    if match:
        host, port_text = match.group(1), match.group(2)
        tls = bool(re.search(r"--ssl|-C\b|--tls", raw, re.I))
        try:
            port = int(port_text)
        except ValueError:
            return None
        if not (0 < port <= 65535):
            return None
        return ParsedTarget(host=host, port=port, tls=tls, scheme="ssl" if tls else "tcp", raw=raw)

    if "://" in raw:
        from urllib.parse import urlparse

        parsed = urlparse(raw)
        scheme = (parsed.scheme or "").lower()
        if scheme not in {"http", "https", "tcp", "ssl", "tls", "nc", "raw"}:
            return None
        host = parsed.hostname or ""
        if not host:
            return None
        port = parsed.port or (443 if scheme == "https" else 80 if scheme == "http" else default_port)
        if not port and default_port:
            port = default_port
        if not port or not (0 < int(port) <= 65535):
            return None
        tls = scheme in {"https", "ssl", "tls"}
        return ParsedTarget(host=host, port=int(port), tls=tls, scheme=scheme, raw=raw)

    # bare host:port (IPv6 in brackets)
    if raw.startswith("["):
        end = raw.find("]")
        if end < 0 or not raw[end + 1:].startswith(":"):
            return None
        host, port_text = raw[1:end], raw[end + 2:]
    elif ":" in raw:
        host, port_text = raw.rsplit(":", 1)
    elif default_port:
        host, port_text = raw, str(default_port)
    else:
        return None
    try:
        port = int(port_text)
    except ValueError:
        return None
    if not host or not (0 < port <= 65535):
        return None
    return ParsedTarget(host=host, port=port, tls=False, scheme="tcp", raw=raw)


# --------------------------------------------------------------------------- #
# banner / cost model
# --------------------------------------------------------------------------- #


@dataclass
class CostModel:
    """What the banner says about quota and pacing."""

    block_size: int = 16
    max_note: int = 512
    budget: int | None = None
    budget_unit: str = "notes"
    burst: float | None = None
    refill_per_second: float | None = None
    charge: str = "block"  # block | byte | request

    def as_dict(self) -> dict[str, Any]:
        return {
            "block_size": self.block_size,
            "max_note": self.max_note,
            "budget": self.budget,
            "budget_unit": self.budget_unit,
            "burst": self.burst,
            "refill_per_second": self.refill_per_second,
            "charge": self.charge,
        }

    def blocks(self, note_len: int) -> int:
        return max(1, math.ceil(max(0, int(note_len)) / max(1, self.block_size)))

    def note_cost(self, note_len: int) -> float:
        if self.charge == "request":
            return 1.0
        if self.charge == "byte":
            return float(max(0, int(note_len)))
        return float(self.blocks(note_len))

    def estimate(
        self,
        secret_len: int,
        *,
        candidates: int = 256,
        sessions: int = 1,
        slots: int | None = None,
    ) -> dict[str, Any]:
        """Estimate notes/tokens and wall time for a packed byte-at-a-time run."""
        secret_len = max(1, int(secret_len))
        sessions = max(1, int(sessions))
        slots = max(1, int(slots or self.max_note // max(1, self.block_size)))
        per_session = max(1, math.ceil(candidates / sessions))
        rounds = max(1, math.ceil(per_session / slots))
        tokens_per_byte = 1 + per_session  # one target note + candidate blocks
        # One target note plus `rounds` candidate notes per byte per session.
        notes = secret_len * sessions * (1 + rounds)
        per_session_tokens = secret_len * tokens_per_byte
        total_tokens = per_session_tokens * sessions
        wall = None
        if self.refill_per_second and self.burst is not None and self.refill_per_second > 0:
            # Buckets are per connection, so each session drains only its own.
            wall = max(0.0, (per_session_tokens - self.burst) / self.refill_per_second)
        if wall is not None:
            wall += secret_len * 0.05  # round-trip / processing floor
        return {
            "secret_len": secret_len,
            "candidates": candidates,
            "sessions": sessions,
            "slots_per_note": slots,
            "candidate_rounds_per_byte": rounds,
            "notes": notes,
            "tokens": total_tokens,
            "tokens_per_byte": tokens_per_byte,
            "tokens_per_session": per_session_tokens,
            "wall_seconds": None if wall is None else round(wall, 2),
            "budget": self.budget,
            "budget_unit": self.budget_unit,
            "fits_budget": None if self.budget is None else notes <= self.budget,
        }


@dataclass
class OracleAdapter:
    """Field mapping for a line-delimited JSON encryption service."""

    cmd_field: str = "cmd"
    file_cmd: str = "file"
    note_field: str = "note"
    nonce_field: str = "nonce"
    ct_field: str = ""
    next_nonce_field: str = "next_nonce"
    ok_field: str = "ok"
    error_field: str = "error"

    def request(self, note: bytes, nonce: str = "") -> dict[str, Any]:
        body: dict[str, Any] = {self.cmd_field: self.file_cmd, self.note_field: note.hex()}
        if self.nonce_field and nonce:
            body[self.nonce_field] = nonce
        return body


def _as_dict(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    if isinstance(value, str) and value.strip():
        try:
            parsed = json.loads(value)
            return parsed if isinstance(parsed, dict) else {}
        except (TypeError, ValueError):
            return {}
    return {}


def _field_with_placeholder(template: dict[str, Any], needle: str) -> str:
    for key, value in template.items():
        if needle in str(key).lower() or needle in str(value).lower():
            return str(key)
    return ""


def adapter_from_banner(banner: dict[str, Any]) -> OracleAdapter | None:
    """Infer the request field names from the banner's own request template."""
    counter_note = _as_dict(banner.get("counter_note"))
    template = _as_dict(counter_note.get("request"))
    if not template:
        template = _as_dict(banner.get("request"))
    if not template:
        return None
    cmd_field = _field_with_placeholder(template, "cmd") or _field_with_placeholder(template, "command")
    note_field = (
        _field_with_placeholder(template, "note")
        or _field_with_placeholder(template, "msg")
        or _field_with_placeholder(template, "data")
        or _field_with_placeholder(template, "plain")
    )
    nonce_field = _field_with_placeholder(template, "nonce")
    if not note_field:
        # Pick the last field whose placeholder looks like hex and is not the nonce.
        hex_fields = [
            key for key, value in template.items()
            if "hex" in str(value).lower() and key != nonce_field
        ]
        note_field = hex_fields[0] if hex_fields else ""
    if not note_field:
        return None
    file_cmd = str(template.get(cmd_field) or "").strip() if cmd_field else ""
    if not file_cmd:
        for candidate in ("file", "encrypt", "seal", "oracle", "query", "note"):
            if candidate in [str(item).lower() for item in banner.get("commands") or []]:
                file_cmd = candidate
                break
    if not file_cmd:
        file_cmd = "file"
    return OracleAdapter(
        cmd_field=cmd_field or "cmd",
        file_cmd=file_cmd,
        note_field=note_field,
        nonce_field=nonce_field,
        next_nonce_field="next_nonce",
        ok_field="ok",
        error_field="error",
    )


def parse_banner(text: str | dict[str, Any]) -> dict[str, Any]:
    """Normalize a banner (JSON line or already-parsed dict) and its cost model."""
    raw_text = text if isinstance(text, str) else json.dumps(text)
    obj = _as_dict(text)
    rate = _as_dict(obj.get("rate_limit") or obj.get("rate") or {})
    counter_note = _as_dict(obj.get("counter_note") or {})
    charged = str(rate.get("charged") or obj.get("charged") or "").lower()
    # "per 16-byte block" contains both words; block is the metering unit.
    if "block" in charged:
        charge = "block"
    elif "byte" in charged:
        charge = "byte"
    elif "request" in charged or "note" in charged:
        charge = "request"
    else:
        charge = "block"

    budget_raw = obj.get("budget")
    try:
        budget = int(budget_raw) if budget_raw is not None else None
    except (TypeError, ValueError):
        budget = None
    budget_unit = str(counter_note.get("budget_counts") or "notes").lower()
    if "note" in budget_unit:
        budget_unit = "notes"
    elif "byte" in budget_unit:
        budget_unit = "bytes"
    elif "block" in budget_unit:
        budget_unit = "blocks"
    else:
        budget_unit = "requests"

    def _num(value: Any) -> float | None:
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    max_note = (
        obj.get("max_note")
        or obj.get("max_note_bytes")
        or obj.get("max_plaintext")
        or 512
    )
    try:
        max_note = int(max_note)
    except (TypeError, ValueError):
        max_note = 512

    cost = CostModel(
        block_size=16,
        max_note=max_note,
        budget=budget,
        budget_unit=budget_unit,
        burst=_num(rate.get("burst") or obj.get("burst")),
        refill_per_second=_num(
            rate.get("refill_per_second") or rate.get("refill") or obj.get("refill_per_second")
        ),
        charge=charge,
    )
    filed_as = str(obj.get("filed_as") or "")
    cipher = str(obj.get("cipher") or "")
    lowered = raw_text.lower()
    oracle_like = bool(
        ("ecb" in cipher.lower() and ("||" in filed_as or "note" in filed_as.lower()))
        or "ecb(" in lowered
        or "chosen plaintext" in lowered
        or "encryption oracle" in lowered
    )
    return {
        "text": raw_text[:20_000],
        "json": obj,
        "cipher": cipher,
        "filed_as": filed_as,
        "commands": [str(item) for item in obj.get("commands") or []],
        "max_note": max_note,
        "budget": budget,
        "budget_unit": budget_unit,
        "first_nonce": str(obj.get("first_nonce") or obj.get("nonce") or ""),
        "cost": cost,
        "anonymous": bool(obj.get("anonymous") or obj.get("no_nonce")),
        "adapter": adapter_from_banner(obj),
        "oracle_like": oracle_like,
        "free_commands": [str(item) for item in counter_note.get("free") or obj.get("free") or []],
    }


# --------------------------------------------------------------------------- #
# transport + JSON-line oracle
# --------------------------------------------------------------------------- #


class SocketTransport:
    """Newline-delimited transport with bounded buffering and TLS support."""

    def __init__(
        self,
        host: str,
        port: int,
        *,
        tls: bool = False,
        timeout: float = 30.0,
        max_line: int = 2_000_000,
    ):
        self.host = host
        self.port = int(port)
        self.tls = bool(tls)
        self.timeout = float(timeout)
        self.max_line = int(max_line)
        self.sock: socket.socket | None = None
        self.buf = bytearray()
        self.sent = 0
        self.received = 0
        self._lock = threading.RLock()

    def connect(self) -> "SocketTransport":
        raw = socket.create_connection((self.host, self.port), timeout=self.timeout)
        raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        if self.tls:
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            raw = ctx.wrap_socket(raw, server_hostname=self.host)
        raw.settimeout(self.timeout)
        self.sock = raw
        return self

    def send_line(self, data: bytes) -> None:
        if self.sock is None:
            raise OracleError("transport is not connected")
        payload = data if data.endswith(b"\n") else data + b"\n"
        with self._lock:
            self.sock.sendall(payload)
            self.sent += len(payload)

    def recv_line(self, timeout: float | None = None) -> bytes:
        if self.sock is None:
            raise OracleError("transport is not connected")
        deadline = None if timeout is None else time.monotonic() + max(0.01, timeout)
        with self._lock:
            while True:
                index = self.buf.find(b"\n")
                if index >= 0:
                    line = bytes(self.buf[:index])
                    del self.buf[: index + 1]
                    self.received += len(line) + 1
                    return line
                if len(self.buf) > self.max_line:
                    raise OracleError("response line exceeds max_line")
                if deadline is not None:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise OracleTimeout("timed out reading a response line")
                    self.sock.settimeout(remaining)
                else:
                    self.sock.settimeout(self.timeout)
                try:
                    chunk = self.sock.recv(65536)
                except (socket.timeout, TimeoutError) as exc:
                    raise OracleTimeout("timed out reading a response line") from exc
                if not chunk:
                    raise OracleError("connection closed by peer")
                self.buf.extend(chunk)

    def close(self) -> None:
        with self._lock:
            if self.sock is not None:
                try:
                    self.sock.close()
                finally:
                    self.sock = None


class JsonLineOracle:
    """Drive a line-delimited JSON encryption oracle."""

    def __init__(
        self,
        host: str,
        port: int,
        *,
        tls: bool = False,
        timeout: float = 30.0,
        adapter: OracleAdapter | None = None,
        transport: SocketTransport | None = None,
        banner: dict[str, Any] | None = None,
    ):
        self.host = host
        self.port = int(port)
        self.tls = bool(tls)
        self.timeout = float(timeout)
        self.transport = transport or SocketTransport(host, port, tls=tls, timeout=timeout)
        self.adapter = adapter
        self.banner = banner or {}
        self.parsed = parse_banner(self.banner) if self.banner else {}
        self.nonce = ""
        self.calls = 0
        self.tokens = 0

    @classmethod
    def connect(cls, host: str, port: int, *, tls: bool = False, timeout: float = 30.0) -> "JsonLineOracle":
        oracle = cls(host, port, tls=tls, timeout=timeout)
        oracle.transport.connect()
        line = oracle.transport.recv_line(timeout=timeout)
        oracle.banner = _as_dict(line.decode("utf-8", "replace"))
        if not oracle.banner:
            raise OracleError(f"banner is not JSON: {line[:200]!r}")
        oracle.parsed = parse_banner(oracle.banner)
        oracle.adapter = oracle.parsed.get("adapter") or adapter_from_banner(oracle.banner)
        if oracle.adapter is None:
            raise OracleError("could not infer the request field names from the banner")
        oracle.nonce = str(oracle.parsed.get("first_nonce") or "")
        return oracle

    def _json_request(self, body: dict[str, Any]) -> dict[str, Any]:
        self.transport.send_line(json.dumps(body, separators=(",", ":")).encode())
        line = self.transport.recv_line()
        self.calls += 1
        parsed = _as_dict(line.decode("utf-8", "replace"))
        if not parsed:
            raise OracleError(f"response is not JSON: {line[:300]!r}")
        return parsed

    def command(self, name: str, **fields: Any) -> dict[str, Any]:
        assert self.adapter is not None
        body = {self.adapter.cmd_field: name, **fields}
        return self._json_request(body)

    def _detect_ct_field(self, response: dict[str, Any]) -> str:
        for key in _CT_KEYS:
            value = response.get(key)
            if isinstance(value, str) and len(value) >= 32 and _HEX_RE.match(value) and len(value) % 2 == 0:
                return key
        for key, value in response.items():
            if key in _NONCE_KEYS or key in ("left", "waited_s", "tokens_left"):
                continue
            if isinstance(value, str) and len(value) >= 32 and _HEX_RE.match(value) and len(value) % 2 == 0:
                return key
        raise OracleError(f"no ciphertext field in response keys: {sorted(response)}")

    def file(self, note: bytes) -> bytes:
        assert self.adapter is not None
        body = self.adapter.request(note, self.nonce)
        response = self._json_request(body)
        ok_value = response.get(self.adapter.ok_field)
        if ok_value is False or response.get("success") is False:
            raise OracleError(str(response.get(self.adapter.error_field) or response))
        if not self.adapter.ct_field:
            self.adapter.ct_field = self._detect_ct_field(response)
        next_nonce = response.get(self.adapter.next_nonce_field)
        if isinstance(next_nonce, str) and next_nonce:
            self.nonce = next_nonce
        cost = self.parsed.get("cost") if self.parsed else None
        if isinstance(cost, CostModel):
            self.tokens += cost.note_cost(len(note))
        ciphertext = response.get(self.adapter.ct_field)
        if not isinstance(ciphertext, str) or len(ciphertext) % 2:
            raise OracleError(f"invalid ciphertext field {self.adapter.ct_field!r}")
        return bytes.fromhex(ciphertext)

    def close(self) -> None:
        self.transport.close()

    def __enter__(self) -> "JsonLineOracle":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()


def _decode_probe_line(line: bytes) -> str:
    return line.decode("utf-8", "replace")


def classify_service_response(
    banner_text: str,
    responses: dict[str, Any] | None = None,
    *,
    parsed: dict[str, Any] | None = None,
) -> str:
    """Classify the protocol from a probe without assuming a banner.

    Returns one of ``ecdh_confirmation_oracle``, ``aes_ecb_oracle``,
    ``json_line``, ``http_fallback``, ``empty`` or ``unknown``.
    """
    responses = responses or {}
    text = (banner_text or "").strip()
    if text.upper().startswith("HTTP/"):
        return "http_fallback"
    for value in responses.values():
        if isinstance(value, str) and value.strip().upper().startswith("HTTP/"):
            return "http_fallback"
    candidates: list[dict[str, Any]] = []
    if parsed:
        candidates.append(parsed)
    for value in responses.values():
        if isinstance(value, dict):
            candidates.append(value)
    for item in candidates:
        keys = {str(key).lower() for key in item}
        if {"p", "g"} <= keys and ({"q", "n", "order"} & keys):
            return "ecdh_confirmation_oracle"
    for item in candidates:
        keys = {str(key).lower() for key in item}
        if ("cipher" in keys or "filed_as" in keys or "cost" in keys) and (
            "first_nonce" in keys or "commands" in keys or "max_note" in keys
        ):
            return "aes_ecb_oracle"
    if candidates:
        return "json_line"
    if not text:
        return "empty"
    return "unknown"


def probe_endpoint(
    host: str,
    port: int,
    *,
    tls: bool = False,
    timeout: float = 10.0,
    commands: Sequence[str] | None = None,
    send_commands: bool = True,
    send_first: Sequence[str] | None = None,
    banner_timeout: float | None = None,
    retries: int = 0,
    backoff: float = 0.5,
) -> dict[str, Any]:
    """Read a service's opening JSON line and optional free commands.

    ``send_first`` supports request-driven protocols that print no banner until
    the client speaks (for example the AICA clearing desk, which only answers
    after ``{"cmd":"help"}``).  When the server is silent, the banner read uses
    a short timeout and the probe continues with the free commands instead of
    failing.  Only quota-free ``help``/``status`` commands are sent.
    """
    attempts = max(0, int(retries)) + 1
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            return _probe_endpoint_once(
                host,
                port,
                tls=tls,
                timeout=timeout,
                commands=commands,
                send_commands=send_commands,
                send_first=send_first,
                banner_timeout=banner_timeout,
            )
        except (OracleError, OracleTimeout, OSError) as exc:
            last_error = exc
            if attempt + 1 < attempts:
                time.sleep(max(0.0, float(backoff)) * (2 ** attempt))
    assert last_error is not None
    raise last_error


def _probe_endpoint_once(
    host: str,
    port: int,
    *,
    tls: bool,
    timeout: float,
    commands: Sequence[str] | None,
    send_commands: bool,
    send_first: Sequence[str] | None,
    banner_timeout: float | None,
) -> dict[str, Any]:
    transport = SocketTransport(host, port, tls=tls, timeout=timeout).connect()
    try:
        responses: dict[str, Any] = {}
        banner_text = ""
        banner_absent = False
        started = time.monotonic()
        if send_first:
            for index, payload in enumerate(send_first):
                text = str(payload)
                transport.send_line(text.encode())
                line = transport.recv_line(timeout=timeout)
                decoded = _decode_probe_line(line)
                responses[f"send_first_{index + 1}"] = (
                    _as_dict(decoded) or decoded[:20_000]
                )
                if index == 0:
                    banner_text = decoded
        else:
            try:
                line = transport.recv_line(
                    timeout=min(float(timeout), float(banner_timeout))
                    if banner_timeout
                    else float(timeout)
                )
                banner_text = _decode_probe_line(line)
            except OracleTimeout:
                banner_absent = True
        parsed = parse_banner(banner_text) if banner_text else {}
        if send_commands:
            names = list(commands or ["help", "status"])
            free = {str(item).lower() for item in (parsed or {}).get("free_commands") or []}
            if free:
                names = [name for name in names if name.lower() in free]
            for name in names:
                try:
                    transport.send_line(json.dumps({"cmd": name}).encode())
                    line = transport.recv_line(timeout=timeout)
                    decoded = _decode_probe_line(line)
                    responses[name] = _as_dict(decoded) or decoded[:20_000]
                except (OracleError, OracleTimeout) as exc:
                    responses[name] = {"error": str(exc)}
        return {
            "banner_text": banner_text,
            "banner": parsed,
            "responses": responses,
            "cost_model": (parsed or {}).get("cost"),
            "protocol": classify_service_response(banner_text, responses, parsed=parsed),
            "banner_absent": banner_absent,
            "send_first": bool(send_first),
            "elapsed_seconds": round(time.monotonic() - started, 3),
        }
    finally:
        transport.close()


# --------------------------------------------------------------------------- #
# byte-at-a-time recovery
# --------------------------------------------------------------------------- #


def detect_block_size(oracle: JsonLineOracle, max_probe: int = 32) -> int:
    """Find the cipher block size from ciphertext length steps."""
    previous = len(oracle.file(b""))
    for length in range(1, max(1, max_probe) + 1):
        current = len(oracle.file(b"\x00" * length))
        if current != previous:
            step = abs(current - previous)
            if step in (8, 16, 32, 64):
                return step
            break
        previous = current
    return 16


def estimate_secret_length(oracle: JsonLineOracle, block_size: int = 16) -> int:
    """Recover the secret length from the PKCS#7 length step.

    ``total(0) = block * ceil((S + 1) / block)``; the first ``L`` in
    ``1..block`` that increases the ciphertext length gives ``S = total(0) - L``.
    """
    base = len(oracle.file(b""))
    for length in range(1, max(1, block_size) + 1):
        current = len(oracle.file(b"\x00" * length))
        if current != base:
            secret_len = base - length
            if secret_len > 0:
                return secret_len
            break
    return max(1, base - 1)


def strip_pkcs7(data: bytes, block_size: int = 16) -> bytes:
    if data and len(data) % max(1, block_size) == 0:
        pad = data[-1]
        if 1 <= pad <= block_size and data.endswith(bytes([pad]) * pad):
            return data[:-pad]
    return data


@dataclass
class RecoveryResult:
    secret: bytes
    recovered: int
    elapsed_seconds: float
    calls: int
    tokens: float
    per_byte_seconds: list[float] = field(default_factory=list)

    @property
    def text(self) -> str:
        return self.secret.decode("utf-8", errors="replace")

    def as_dict(self) -> dict[str, Any]:
        return {
            "secret_hex": self.secret.hex(),
            "secret_text": self.text,
            "recovered": self.recovered,
            "elapsed_seconds": round(self.elapsed_seconds, 2),
            "calls": self.calls,
            "tokens": self.tokens,
            "per_byte_seconds": [round(item, 3) for item in self.per_byte_seconds],
        }


def _round_worker(
    client: JsonLineOracle,
    index: int,
    prefix: bytes,
    values: Sequence[int],
    block_size: int,
) -> int | None:
    if not values:
        return None
    length = (block_size - 1 - index) % block_size
    note = b"\x00" * length
    ciphertext = client.file(note)
    position = length + index
    if position % block_size != block_size - 1:
        raise OracleError("alignment error in byte-at-a-time recovery")
    block_start = position - position % block_size
    known = (note + prefix)[block_start: block_start + block_size - 1]
    if len(known) != block_size - 1:
        raise OracleError("not enough known bytes for the target block")
    target = ciphertext[block_start: block_start + block_size]
    if len(target) != block_size:
        raise OracleError("target block is outside the ciphertext")
    blob = b"".join(known + bytes([value]) for value in values)
    response = client.file(blob)
    for offset, value in enumerate(values):
        start = offset * block_size
        if response[start: start + block_size] == target:
            return int(value)
    return None


def recover_parallel(
    clients: Sequence[JsonLineOracle],
    secret_len: int,
    *,
    block_size: int = 16,
    max_note: int = 512,
    slots: int | None = None,
    order: Iterable[int] | None = None,
    deadline: float | None = None,
    progress: Callable[[int, int, bytes], None] | None = None,
) -> RecoveryResult:
    """Recover ``secret_len`` bytes using one or more independent sessions.

    ``slots`` is the number of candidate blocks per request. It defaults to
    ``max_note // block_size`` (maximum packing); lowering it lets more
    sessions each test a smaller slice, which is faster when every connection
    has its own token bucket.
    """
    clients = list(clients)
    if not clients:
        raise OracleError("at least one oracle client is required")
    block_size = max(1, int(block_size))
    slots = max(1, int(slots or (int(max_note) // block_size)))
    max_slots = max(1, int(max_note) // block_size)
    slots = min(slots, max_slots)
    alphabet = bytes(order if order is not None else range(256))
    if not alphabet:
        raise OracleError("candidate alphabet is empty")
    started = time.monotonic()
    prefix = bytearray()
    per_byte: list[float] = []
    pool = ThreadPoolExecutor(max_workers=len(clients))
    try:
        for index in range(max(0, int(secret_len))):
            byte_started = time.monotonic()
            if deadline is not None and time.monotonic() > deadline:
                raise OracleTimeout(
                    f"deadline reached after {len(prefix)} bytes",
                    partial=bytes(prefix),
                    recovered=len(prefix),
                )
            found: int | None = None
            for offset in range(0, len(alphabet), slots * len(clients)):
                futures = []
                for worker, client in enumerate(clients):
                    begin = offset + worker * slots
                    values = alphabet[begin: begin + slots]
                    if values:
                        futures.append(
                            pool.submit(_round_worker, client, index, bytes(prefix), values, block_size)
                        )
                matches = [future.result() for future in futures]
                matches = [value for value in matches if value is not None]
                if len(set(matches)) > 1:
                    raise OracleError(
                        "different sessions returned different secret bytes; "
                        "the targets do not share the same secret"
                    )
                if matches:
                    found = matches[0]
                    break
            if found is None:
                raise OracleError(
                    f"no candidate matched at byte {index} (recovered {len(prefix)} bytes)"
                )
            prefix.append(found)
            per_byte.append(time.monotonic() - byte_started)
            if progress is not None:
                progress(index, found, bytes(prefix))
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    elapsed = time.monotonic() - started
    calls = sum(client.calls for client in clients)
    tokens = sum(client.tokens for client in clients)
    return RecoveryResult(
        secret=bytes(prefix),
        recovered=len(prefix),
        elapsed_seconds=elapsed,
        calls=calls,
        tokens=tokens,
        per_byte_seconds=per_byte,
    )


def estimate_attack(
    cost: CostModel,
    secret_len: int,
    *,
    candidates: int = 256,
    sessions: int = 8,
    slots: int | None = None,
) -> dict[str, Any]:
    """Convenience wrapper for plan/feasibility output."""
    return cost.estimate(
        secret_len, candidates=candidates, sessions=sessions, slots=slots
    )
