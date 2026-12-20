"""ECDSA/DSA nonce-reuse recovery.

When two signatures share the same nonce ``k`` (or the nonce is known), the
private key falls out of the signature equation:

    s = k^-1 (z + r d)  mod n

This is the most common ECC CTF mistake and needs no lattice or Sage.
"""

from __future__ import annotations

from typing import Any


def _parse(value: Any) -> int:
    if isinstance(value, int):
        return value
    text = str(value).strip().replace("_", "").replace(" ", "")
    return int(text, 0)


def recover_from_reused_nonce(
    n: int,
    r: int,
    s1: int,
    z1: int,
    s2: int,
    z2: int,
) -> dict[str, Any]:
    """Recover k and d from two signatures with the same nonce."""
    n = _parse(n)
    r, s1, z1, s2, z2 = (_parse(value) for value in (r, s1, z1, s2, z2))
    denominator = (s1 - s2) % n
    if denominator == 0:
        raise ValueError("s1 == s2 mod n; the signatures are identical or use different keys")
    try:
        k = (z1 - z2) * pow(denominator, -1, n) % n
        d = (s1 * k - z1) * pow(r, -1, n) % n
    except ValueError as exc:
        raise ValueError(f"non-invertible value modulo n: {exc}") from exc
    verified = (s1 * k - z1 - r * d) % n == 0 and (s2 * k - z2 - r * d) % n == 0
    return {"k": k, "d": d, "n": n, "verified": verified}


def recover_from_known_nonce(n: int, r: int, s: int, z: int, k: int) -> dict[str, Any]:
    """Recover d when the nonce k is known."""
    n = _parse(n)
    r, s, z, k = (_parse(value) for value in (r, s, z, k))
    try:
        d = (s * k - z) * pow(r, -1, n) % n
    except ValueError as exc:
        raise ValueError(f"non-invertible value modulo n: {exc}") from exc
    verified = (s * k - z - r * d) % n == 0
    return {"k": k, "d": d, "n": n, "verified": verified}


def signature_from_key(n: int, r: int, s: int, z: int, d: int) -> dict[str, Any]:
    """Check a signature and return the implied k."""
    n = _parse(n)
    r, s, z, d = (_parse(value) for value in (r, s, z, d))
    k = (z + r * d) * pow(s, -1, n) % n
    return {"k": k, "valid": pow(k, -1, n) * (z + r * d) % n == s}
