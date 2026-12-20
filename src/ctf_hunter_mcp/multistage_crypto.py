"""Helpers for inverting multi-stage RSA/LFSR/lattice/AES oracle payloads.

The generic pattern appears in layered crypto/reverse challenges where a JSON
output publishes several coupled sub-problems (close-prime RSA, Wiener-style
small private exponent, LFSR leakage, subset-sum projection, and a final
AES-CBC ciphertext whose key/IV depend on the recovered fragments).  Every
step is deterministic and bounded; success is confirmed by AES PKCS#7 padding
and printable plaintext.
"""

from __future__ import annotations

import hashlib
import json
import math
import struct
from typing import Any

try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import unpad
except Exception:  # pragma: no cover - optional dependency
    AES = None  # type: ignore[assignment]
    unpad = None  # type: ignore[assignment]


def _parse_int(value: Any) -> int:
    if isinstance(value, int):
        return value
    text = str(value).strip().replace("_", "")
    if not text:
        raise ValueError("empty integer value")
    return int(text, 16) if text.lower().startswith("0x") else int(text)


def _fragment_bytes(value: int, size: int = 16) -> bytes:
    raw = value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
    if len(raw) > size:
        raise ValueError(f"RSA fragment is larger than {size} bytes")
    return raw.rjust(size, b"\0")


def fermat_factor(n: int, *, max_steps: int = 1_000_000) -> tuple[int, int]:
    """Factor ``n`` when p and q are close (q = nextprime(p + small))."""
    if n <= 0:
        raise ValueError("fermat requires positive n")
    a = math.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(max_steps):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            p, q = a - b, a + b
            if p > 1 and p * q == n:
                return p, q
        a += 1
    raise ValueError("fermat factorisation failed")


def wiener_attack(n: int, e: int) -> tuple[int, int, int]:
    """Recover a small private exponent ``d`` (and factors) from (n, e)."""
    num, den = e, n
    cf: list[int] = []
    while den:
        q, r = divmod(num, den)
        cf.append(q)
        num, den = den, r
    p2, p1 = 0, 1
    q2, q1 = 1, 0
    for a in cf:
        p = a * p1 + p2
        q = a * q1 + q2
        k, d = p, q
        if k and (e * d - 1) % k == 0:
            phi = (e * d - 1) // k
            s = n - phi + 1
            disc = s * s - 4 * n
            if disc >= 0:
                r = math.isqrt(disc)
                if r * r == disc:
                    p_ = (s + r) // 2
                    q_ = (s - r) // 2
                    if p_ * q_ == n:
                        return d, p_, q_
        p2, p1 = p1, p
        q2, q1 = q1, q
    raise ValueError("wiener attack failed")


def berlekamp_massey(sequence: list[int]) -> tuple[int, list[int]]:
    """Return linear complexity ``L`` and connection polynomial ``C`` over GF(2)."""
    n = len(sequence)
    c = [1]
    b = [1]
    length = 0
    shift = 1
    for index in range(n):
        discrepancy = sequence[index]
        for j in range(1, length + 1):
            discrepancy ^= c[j] & sequence[index - j]
        if discrepancy == 0:
            shift += 1
            continue
        previous = c[:]
        if len(c) < len(b) + shift:
            c += [0] * (len(b) + shift - len(c))
        for j in range(len(b)):
            c[j + shift] ^= b[j]
        if 2 * length <= index:
            length = index + 1 - length
            b = previous
            shift = 1
        else:
            shift += 1
    return length, c


def predict_lfsr_bits(leaked: list[int], count: int) -> tuple[int, list[int]]:
    if not leaked or any(bit not in (0, 1) for bit in leaked):
        raise ValueError("LFSR leakage must be a non-empty bit list")
    length, connection = berlekamp_massey(leaked)
    sequence = list(leaked)
    while len(sequence) < len(leaked) + max(0, count):
        bit = 0
        for j in range(1, length + 1):
            bit ^= connection[j] & sequence[-j]
        sequence.append(bit)
    return length, sequence[len(leaked):len(leaked) + count]


def subset_sum_mitm(
    basis: list[int], target: int, *, max_solutions: int = 256
) -> list[int]:
    """Return bitmasks whose selected ``basis`` entries sum to ``target``."""
    n = len(basis)
    if n == 0 or n > 48:
        raise ValueError("subset-sum basis size must be between 1 and 48")
    half = n // 2
    left: dict[int, int] = {}
    for mask in range(1 << half):
        total = 0
        for index in range(half):
            if (mask >> index) & 1:
                total += basis[index]
        left.setdefault(total, mask)
    solutions: list[int] = []
    for mask2 in range(1 << (n - half)):
        total = 0
        for index in range(n - half):
            if (mask2 >> index) & 1:
                total += basis[half + index]
        need = target - total
        mask1 = left.get(need)
        if mask1 is not None:
            solutions.append(mask1 | (mask2 << half))
            if len(solutions) >= max_solutions:
                break
    return solutions


def _looks_like_payload(text: str, *, threshold: float = 0.75) -> bool:
    if not text:
        return False
    printable = sum(
        1 for char in text
        if char.isprintable() or char in "\r\n\t"
    )
    return printable / len(text) >= threshold


def decrypt_multistage_payload(data: dict[str, Any]) -> dict[str, Any]:
    """Invert an ``output.json`` containing omega/psi/delta/lambda/sigma phases."""
    if AES is None or unpad is None:  # pragma: no cover
        raise RuntimeError("pycryptodome is required for AES-CBC decryption")
    omega = data["phase_omega"]
    psi = data["phase_psi"]
    delta = data["phase_delta"]
    lam = data["phase_lambda"]
    sigma = data["phase_sigma"]

    n1 = _parse_int(omega.get("hilbert_dimension") or omega["modulus"])
    e1 = _parse_int(omega.get("observation_operator") or omega.get("exponent", "0x10001"))
    c1 = _parse_int(omega.get("collapsed_state") or omega["ciphertext"])
    p1, q1 = fermat_factor(n1)
    phi1 = (p1 - 1) * (q1 - 1)
    d1 = pow(e1, -1, phi1)
    frag_omega = _fragment_bytes(pow(c1, d1, n1))

    n2 = _parse_int(psi.get("field_dimension") or psi["modulus"])
    e2 = _parse_int(psi.get("amplitude_operator") or psi.get("exponent"))
    c2 = _parse_int(psi.get("collapsed_state") or psi["ciphertext"])
    w, p2, q2 = wiener_attack(n2, e2)
    if p2 * q2 != n2:
        raise ValueError("wiener factors failed verification")
    frag_psi = _fragment_bytes(pow(c2, w, n2))

    leaked_raw = delta.get("environmental_leakage")
    if isinstance(leaked_raw, str):
        leaked = [1 if char == "1" else 0 for char in leaked_raw if char in "01"]
    else:
        leaked = [int(bit) & 1 for bit in leaked_raw]
    predict_count = int(delta.get("predict_bits") or delta.get("next_bits") or 128)
    linear_complexity, next_bits = predict_lfsr_bits(leaked, predict_count)
    if len(next_bits) % 8:
        next_bits = next_bits[: len(next_bits) - len(next_bits) % 8]
    frag_delta = int("".join(map(str, next_bits)), 2).to_bytes(len(next_bits) // 8, "big")

    basis = [_parse_int(item) for item in lam.get("projected_basis") or lam.get("basis") or []]
    target = _parse_int(lam.get("lattice_projection") or lam.get("target"))
    solutions = subset_sum_mitm(basis, target)
    if not solutions:
        raise ValueError("no subset-sum solution found")

    master_key = hashlib.sha256(frag_omega + frag_psi + frag_delta).digest()
    ciphertext = bytes.fromhex(str(sigma.get("collapsed_eigenstate") or sigma["ciphertext"]).strip())
    plaintexts: list[dict[str, Any]] = []
    for mask in solutions:
        iv_eig = 0
        for index in range(len(basis)):
            if (mask >> index) & 1:
                iv_eig |= 1 << (len(basis) - 1 - index)
        iv = hashlib.sha256(struct.pack(">I", iv_eig & 0xFFFFFFFF)).digest()[:16]
        try:
            raw = AES.new(master_key, AES.MODE_CBC, iv).decrypt(ciphertext)
            plain = unpad(raw, AES.block_size)
        except ValueError:
            continue
        text = plain.decode("utf-8", errors="replace")
        if not _looks_like_payload(text):
            continue
        plaintexts.append({
            "iv_eigenvalue": iv_eig,
            "subset_mask": mask,
            "plaintext": text,
        })
    if not plaintexts:
        raise ValueError("AES-CBC padding/printability check failed for all subset solutions")
    return {
        "ok": True,
        "fermat": {"p_bits": p1.bit_length(), "q_bits": q1.bit_length(), "verified": p1 * q1 == n1},
        "wiener": {"w_bits": w.bit_length(), "verified": p2 * q2 == n2},
        "lfsr": {
            "linear_complexity": linear_complexity,
            "leaked_bits": len(leaked),
            "predicted_bits": len(next_bits),
        },
        "subset_sum": {"solutions": len(solutions), "basis_size": len(basis)},
        "fragments": {
            "omega": frag_omega.hex(),
            "psi": frag_psi.hex(),
            "delta": frag_delta.hex(),
        },
        "plaintexts": plaintexts,
    }


def extract_multistage_payload(text: str) -> dict[str, Any] | None:
    """Find and parse a JSON object with the five phase keys inside text."""
    decoder = json.JSONDecoder()
    index = 0
    while index < len(text):
        start = text.find("{", index)
        if start < 0:
            return None
        try:
            value, end = decoder.raw_decode(text[start:])
        except ValueError:
            index = start + 1
            continue
        if isinstance(value, dict) and {
            "phase_omega", "phase_psi", "phase_delta", "phase_lambda", "phase_sigma"
        }.issubset(value):
            return value
        index = start + max(1, end)
    return None
