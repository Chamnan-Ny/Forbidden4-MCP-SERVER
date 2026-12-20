# CTF Crypto - Elliptic Curve Attacks - Small Subgroup Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE62C7A99298803B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#small-subgroup-attacks
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Check curve order for small factors Pohlig-Hellman: solve DLP (Discrete Logarithm Problem) in small subgroups, combine with CRT (Chinese Remainder Theorem)

## Concept

Apply the documented Small Subgroup Attacks technique when a challenge shows the same pattern.

## Objective

Apply the documented Small Subgroup Attacks technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Check curve order for small factors Pohlig-Hellman: solve DLP (Discrete Logarithm Problem) in small subgroups, combine with CRT (Chinese Remainder Theorem)
- Small Subgroup Attacks

## Tools

python, sage, sympy

## Phases

### analysis: Recognize Small Subgroup Attacks

Check curve order for small factors Pohlig-Hellman: solve DLP (Discrete Logarithm Problem) in small subgroups, combine with CRT (Chinese Remainder Theorem)

### exploitation: Small Subgroup Attacks

Apply the documented small subgroup attacks technique with challenge-specific parameters and inspect the result.

```python
from sympy import factorint
# Pure-Python ECC basics via py_ecc / ecdsa (no Sage)
# For curve y^2 = x^3 + a*x + b over GF(p), use ecdsa library:
from ecdsa.ellipticcurve import CurveFp, Point

curve = CurveFp(p, a, b)
G = Point(curve, Gx, Gy, order=None)  # set order if known
# Curve order via brute or Schoof (small p) or known value
# For large p, factor order with sympy if order is known:
# factors = factorint(order)
```

### analysis: Small Subgroup Attacks (implementation 2)

Apply the documented small subgroup attacks technique with challenge-specific parameters and inspect the result.

```python
# SageMath ECC basics
E = EllipticCurve(GF(p), [a, b])
G = E.gens()[0]  # generator
order = E.order()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#small-subgroup-attacks

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
