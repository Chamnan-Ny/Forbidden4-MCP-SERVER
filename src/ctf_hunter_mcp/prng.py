"""PRNG recovery for LCGs and Python's MT19937.

Two recurring CTF patterns:

* A linear congruential generator leaks consecutive outputs; recover the
  modulus, multiplier, and increment, then predict the next value.
* A service leaks 624 consecutive ``getrandbits(32)`` values; untemper them,
  clone the MT19937 state, and predict the next draws.
"""

from __future__ import annotations

import math
import random
from typing import Any

MASK32 = 0xFFFFFFFF


# ---------------------------------------------------------------------------
# LCG


def _inverse(value: int, modulus: int) -> int | None:
    try:
        return pow(value % modulus, -1, modulus)
    except ValueError:
        return None


def recover_lcg(outputs: list[int], modulus: int | None = None) -> dict[str, Any]:
    """Recover ``(m, a, c)`` from at least three consecutive LCG outputs."""
    values = [int(value) for value in outputs]
    if len(values) < 3:
        raise ValueError("need at least three consecutive outputs")
    notes: list[str] = []
    if modulus is None:
        # m divides every t[i+2]*t[i] - t[i+1]^2 for t[i] = x[i+1]-x[i].
        diffs = [values[i + 1] - values[i] for i in range(len(values) - 1)]
        candidates = []
        for i in range(len(diffs) - 2):
            term = abs(diffs[i + 2] * diffs[i] - diffs[i + 1] * diffs[i + 1])
            if term:
                candidates.append(term)
        if not candidates:
            raise ValueError("could not derive a modulus from the differences")
        modulus = 0
        for term in candidates:
            modulus = math.gcd(modulus, term)
        if modulus <= max(values):
            notes.append("derived modulus is not larger than the outputs; it may be a multiple")
    modulus = int(modulus)
    if modulus <= 1:
        raise ValueError("invalid modulus")
    a = _inverse(values[1] - values[0], modulus)
    if a is None:
        raise ValueError("x1-x0 is not invertible modulo m; try another triple")
    multiplier = (values[2] - values[1]) * a % modulus
    increment = (values[1] - multiplier * values[0]) % modulus
    predicted = (multiplier * values[-1] + increment) % modulus
    verified = all(
        (multiplier * values[i] + increment) % modulus == values[i + 1]
        for i in range(len(values) - 1)
    )
    return {
        "modulus": modulus,
        "multiplier": multiplier,
        "increment": increment,
        "predicted": predicted,
        "verified": verified,
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# MT19937


def _undo_right_xor(value: int, shift: int) -> int:
    x = value & MASK32
    for _ in range(6):
        x = value ^ (x >> shift)
    return x & MASK32


def _undo_left_xor_mask(value: int, shift: int, mask: int) -> int:
    x = value & MASK32
    for _ in range(6):
        x = value ^ ((x << shift) & mask)
    return x & MASK32


def _untemper(value: int) -> int:
    value &= MASK32
    # Temper order: >>11, (<<7)&0x9D2C5680, (<<15)&0xEFC60000, >>18.
    x = _undo_right_xor(value, 18)
    x = _undo_left_xor_mask(x, 15, 0xEFC60000)
    x = _undo_left_xor_mask(x, 7, 0x9D2C5680)
    return _undo_right_xor(x, 11)


def clone_mt19937(outputs: list[int]) -> random.Random:
    """Clone Python's MT19937 from 624 consecutive 32-bit outputs."""
    values = [int(value) & MASK32 for value in outputs]
    if len(values) < 624:
        raise ValueError(f"need at least 624 outputs, got {len(values)}")
    state = [_untemper(value) for value in values[:624]]
    clone = random.Random()
    clone.setstate((3, tuple(state + [624]), None))
    return clone


def mt19937_predict(outputs: list[int], count: int = 10) -> list[int]:
    clone = clone_mt19937(outputs)
    return [clone.getrandbits(32) for _ in range(max(1, min(int(count), 1000)))]


def self_check() -> list[str]:
    problems = []
    rng = random.Random(1234)
    values = [rng.getrandbits(32) for _ in range(624)]
    expected = [rng.getrandbits(32) for _ in range(5)]
    predicted = mt19937_predict(values, 5)
    if predicted != expected:
        problems.append(f"MT19937 mismatch: {predicted} != {expected}")
    lcg_outputs = []
    state = 12345
    for _ in range(6):
        state = (1103515245 * state + 12345) % (2**31)
        lcg_outputs.append(state)
    result = recover_lcg(lcg_outputs, modulus=2**31)
    if result["multiplier"] != 1103515245 or result["increment"] != 12345:
        problems.append("LCG recovery mismatch")
    return problems
