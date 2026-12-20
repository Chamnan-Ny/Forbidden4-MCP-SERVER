# CTF Crypto - Elliptic Curve Attacks - MOV Attack (Weil Pairing, embedding degree k≤6)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-194D4D02EC546FDF`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#mov-attack-weil-pairing-embedding-degree-k6
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When to use: Curve order has small embedding degree k = ord_r(p) where r is the prime subgroup order. If k ≤ 6 and p^k - 1 factors with small primes (or F_{p^k} DLP is subexponential), ECDLP reduces to finite-field DLP via Weil/Tate pairing.

## Concept

Apply the documented MOV Attack (Weil Pairing, embedding degree k≤6) technique when a challenge shows the same pattern.

## Objective

Apply the documented MOV Attack (Weil Pairing, embedding degree k≤6) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- When to use: Curve order has small embedding degree k = ord_r(p) where r is the prime subgroup order. If k ≤ 6 and p^k - 1 factors with small primes (or F_{p^k} DLP is subexponenti
- MOV Attack (Weil Pairing, embedding degree k≤6)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize MOV Attack (Weil Pairing, embedding degree k≤6)

When to use: Curve order has small embedding degree k = ord_r(p) where r is the prime subgroup order. If k ≤ 6 and p^k - 1 factors with small primes (or F_{p^k} DLP is subexponential), ECDLP reduces to finite-field DLP via Weil/Tate pairing.

### exploitation: MOV Attack (Weil Pairing, embedding degree k≤6)

Apply the documented mov attack (weil pairing, embedding degree k≤6) technique with challenge-specific parameters and inspect the result.

```python
def embedding_degree(p, r, kmax=6):
    """Embedding degree k = ord_r(p). SymPy n_order first, bounded loop fallback."""
    if r <= 1:
        return None
    try:
        from sympy.ntheory import n_order
        k = n_order(p % r, r)
        return k if k <= kmax else None
    except (ImportError, ValueError):
        pass
    cur = p % r
    for k in range(1, kmax + 1):
        if cur == 1:
            return k
        cur = (cur * p) % r
    return None

def is_mov_vulnerable(p, r):
    k = embedding_degree(p, r, kmax=6)
    if k is None:
        return False, None
    # Optional: check p^k -1 smoothness / field size feasibility
    # For CTF, k<=6 + p^k bitlen < ~2048 often already broken
    return True, k
```

### analysis: MOV Attack (Weil Pairing, embedding degree k≤6) (implementation 2)

Apply the documented mov attack (weil pairing, embedding degree k≤6) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import GF, EllipticCurve

def mov_attack(p, a, b, Gx, Gy, Qx, Qy, r):
    Fp = GF(p)
    E = EllipticCurve(Fp, [a, b])
    G = E(Gx, Gy)
    Q = E(Qx, Qy)
    k = 1
    while (pow(p, k, r) - 1) % r != 0 and k  6:
        return None  # MOV not applicable for large embedding degree
    Fpk = GF(p**k, 'alpha')
    Ek = EllipticCurve(Fpk, [a, b])
    Gk = Ek(Gx, Gy)
    Qk = Ek(Qx, Qy)
    R = None
    cofactor = Ek.order() // r
    for _ in range(100):
        pt = Ek.random_point() * cofactor
        if pt != Ek(0) and pt.weil_pairing(Gk, r) != Fpk(1):
            R = pt
            break
    if R is None:
        return None
    a_pair = Gk.weil_pairing(R, r)
    b_pair = Qk.weil_pairing(R, r)
    # finite-field DLP: b = a^d
    d = b_pair.discrete_log(a_pair)
    return int(d % r)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#mov-attack-weil-pairing-embedding-degree-k6

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
