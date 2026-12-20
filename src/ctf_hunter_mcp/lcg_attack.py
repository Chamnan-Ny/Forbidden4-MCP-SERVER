"""Truncated-linear-congruential-generator recovery via lattice CVP.

A common CTF pattern publishes modulus/multiplier/increment and only the high
bits of consecutive LCG states (for example ``s >> 34``). The low bits form a
bounded vector satisfying linear congruences; fpylll's LLL + CVP recovers the
full states without brute force.
"""

from __future__ import annotations

import hashlib
import json
import math
from typing import Any

# Import fpylll/cysignals once at module import time (normally the MCP server's
# main thread). cysignals installs Python signal handlers during import, which
# raises ValueError if the first import happens inside a technique worker
# thread. Preloading here also makes later worker calls safe.
try:
    from fpylll import CVP, IntegerMatrix, LLL

    _FPYLLL_ERROR: str = ""
except Exception as exc:  # noqa: BLE001 - optional dependency / worker import
    CVP = IntegerMatrix = LLL = None  # type: ignore[assignment]
    _FPYLLL_ERROR = f"{type(exc).__name__}: {exc}"

_INT_KEYS = {
    "modulus": ("m", "modulus", "mod", "M"),
    "multiplier": ("a", "multiplier", "mul", "A"),
    "increment": ("c", "increment", "inc", "C"),
    "leak_bits": ("leak_bits", "hidden_bits", "low_bits", "truncated_bits", "lost_bits"),
}
_READING_KEYS = ("readings", "outputs", "observed", "states", "high_bits")


def _as_int(value: Any) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, int):
        return value
    text = str(value).strip().replace("_", "")
    if not text:
        return None
    try:
        return int(text, 0)
    except ValueError:
        return None


def _dict_params(data: dict[str, Any]) -> dict[str, Any] | None:
    lowered = {str(key).lower(): value for key, value in data.items()}
    params: dict[str, Any] = {}
    for canonical, keys in _INT_KEYS.items():
        for key in keys:
            if key.lower() in lowered:
                value = _as_int(lowered[key.lower()])
                if value is not None:
                    params[canonical] = value
                break
    readings = None
    for key in _READING_KEYS:
        if key in lowered and isinstance(lowered[key], list):
            readings = [_as_int(item) for item in lowered[key]]
            break
    if readings and all(item is not None for item in readings):
        params["readings"] = [int(item) for item in readings]  # type: ignore[arg-type]
    for key in ("ciphertext", "ct", "encrypted", "cipher"):
        if key in lowered:
            params["ciphertext"] = lowered[key]
            break
    for key in ("keystream_states", "key_states", "future_states"):
        if key in lowered:
            value = _as_int(lowered[key])
            if value is not None:
                params["keystream_states"] = value
            break
    if {"modulus", "multiplier", "increment"}.issubset(params) and params.get("readings"):
        return params
    return None


def extract_lcg_params(text: str) -> dict[str, Any] | None:
    """Find a JSON object containing LCG parameters/readings inside text."""
    decoder = json.JSONDecoder()
    index = 0
    while index < len(text):
        start = text.find("{", index)
        if start < 0:
            break
        try:
            value, end = decoder.raw_decode(text[start:])
        except ValueError:
            index = start + 1
            continue
        if isinstance(value, dict):
            params = _dict_params(value)
            if params:
                return params
            # Some challenges nest the parameters in a subobject.
            for item in value.values():
                if isinstance(item, dict):
                    params = _dict_params(item)
                    if params:
                        return params
        index = start + max(1, end)
    return None


def _infer_leak_bits(modulus: int, readings: list[int], explicit: int | None) -> list[int]:
    if explicit and explicit > 0:
        return [int(explicit)]
    bit_length = modulus.bit_length()
    max_bits = max((value.bit_length() for value in readings), default=1)
    guess = max(1, bit_length - max_bits)
    candidates = [guess, guess + 1, guess - 1, guess + 2, guess - 2]
    return list(dict.fromkeys(value for value in candidates if 0 < value < bit_length))


def solve_truncated_lcg(
    modulus: int,
    multiplier: int,
    increment: int,
    leak_bits: int,
    readings: list[int],
    *,
    extra_states: int = 0,
) -> dict[str, Any]:
    """Recover LCG states from high-bit readings using LLL + CVP."""
    if CVP is None or IntegerMatrix is None or LLL is None:
        raise RuntimeError(
            "fpylll is required for truncated LCG recovery"
            + (f" ({_FPYLLL_ERROR})" if _FPYLLL_ERROR else "")
        )
    m = int(modulus)
    a = int(multiplier) % m
    c = int(increment) % m
    l = int(leak_bits)
    values = [int(value) for value in readings]
    k = len(values)
    if m <= 1 or k < 2 or l <= 0 or l >= m.bit_length():
        raise ValueError("invalid LCG parameters or too few readings")
    base = 1 << l
    if any(value < 0 or value * base >= m for value in values):
        raise ValueError("readings are outside the expected high-bit range")
    # s_i = a^i * s_0 + d_i (mod m)
    offsets = [0]
    for _ in range(1, k):
        offsets.append((a * offsets[-1] + c) % m)
    target = [(value * base - offset) % m for value, offset in zip(values, offsets)]
    # Lattice rows: [1, a, a^2, ...] plus m*e_i for i=1..k-1.
    basis = IntegerMatrix(k, k)
    power = 1
    for index in range(k):
        basis[0, index] = power % m
        power = (power * a) % m
    for index in range(1, k):
        basis[index, index] = m
    LLL.reduction(basis)
    closest = CVP.closest_vector(basis, target)
    s0 = int(closest[0]) % m
    states: list[int] = []
    state = s0
    for index in range(k + max(0, int(extra_states))):
        states.append(state)
        state = (a * state + c) % m
    for index, value in enumerate(values):
        if states[index] >> l != value:
            raise ValueError(f"recovered state failed reading check at index {index}")
    if any(not (0 <= item < m) for item in states):
        raise ValueError("recovered state out of range")
    return {
        "modulus": m,
        "multiplier": a,
        "increment": c,
        "leak_bits": l,
        "readings": values,
        "states": states,
        "seed": s0,
        "states_from_readings": states[:k],
        "future_states": states[k:],
    }


def _decode_ciphertext(value: Any) -> bytes:
    if isinstance(value, (bytes, bytearray)):
        return bytes(value)
    if isinstance(value, list):
        return bytes(int(item) & 0xFF for item in value)
    text = str(value or "").strip()
    if not text:
        return b""
    compact = "".join(text.split())
    if compact.lower().startswith("0x"):
        compact = compact[2:]
    try:
        return bytes.fromhex(compact)
    except ValueError:
        pass
    import base64

    try:
        return base64.b64decode(compact + "=" * (-len(compact) % 4))
    except Exception:  # noqa: BLE001
        return b""


def _keystream_candidates(
    seed_state: int,
    params: dict[str, Any],
    length: int,
    *,
    configured_states: int | None = None,
) -> list[dict[str, Any]]:
    """Generate plausible SHA-256 keystream variants from future LCG states."""
    m = int(params["modulus"])
    a = int(params["multiplier"]) % m
    c = int(params["increment"]) % m
    byte_width = max(1, (m.bit_length() + 7) // 8)
    needed = max(1, math.ceil(length / 32)) if length else 1
    count = max(configured_states or 0, needed) + 2
    future: list[int] = []
    state = seed_state
    for _ in range(count):
        state = (a * state + c) % m
        future.append(state)
    candidates: list[dict[str, Any]] = []
    for byteorder in ("big", "little"):
        stream = b"".join(
            hashlib.sha256(item.to_bytes(byte_width, byteorder)).digest()
            for item in future
        )
        candidates.append({
            "mode": "sha256_state_bytes",
            "byteorder": byteorder,
            "keystream": stream,
        })
    return candidates


def decrypt_lcg_ciphertext(
    seed_state: int,
    params: dict[str, Any],
    ciphertext: bytes,
    *,
    configured_states: int | None = None,
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for candidate in _keystream_candidates(
        seed_state, params, len(ciphertext), configured_states=configured_states
    ):
        stream = candidate["keystream"]
        plain = bytes(byte ^ stream[index % len(stream)] for index, byte in enumerate(ciphertext))
        results.append({**candidate, "plaintext": plain})
    return results
