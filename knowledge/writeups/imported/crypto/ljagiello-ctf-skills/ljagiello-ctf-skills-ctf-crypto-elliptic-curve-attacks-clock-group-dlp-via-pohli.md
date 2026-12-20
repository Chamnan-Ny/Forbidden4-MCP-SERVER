# CTF Crypto - Elliptic Curve Attacks - Clock Group DLP via Pohlig-Hellman (LACTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF856DEC702C5B4C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#clock-group-dlp-via-pohlig-hellman-lactf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(the-clock): Diffie-Hellman on unit circle group: x^2 + y^2 = 1 (mod p).

## Concept

Apply the documented Clock Group DLP via Pohlig-Hellman (LACTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Clock Group DLP via Pohlig-Hellman (LACTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- (the-clock): Diffie-Hellman on unit circle group: x^2 + y^2 = 1 (mod p).
- Clock Group DLP via Pohlig-Hellman (LACTF 2026)
- (the-clock): Diffie-Hellman on the unit circle group.
- Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026)

## Tools

python

## Phases

### analysis: Recognize Clock Group DLP via Pohlig-Hellman (LACTF 2026)

(the-clock): Diffie-Hellman on unit circle group: x^2 + y^2 = 1 (mod p).

### exploitation: Clock Group DLP via Pohlig-Hellman (LACTF 2026)

Apply the documented clock group dlp via pohlig-hellman (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
def clock_mul(P, Q, p):
    x1, y1 = P
    x2, y2 = Q
    return ((x1*y2 + y1*x2) % p, (y1*y2 - x1*x2) % p)

def clock_pow(P, n, p):
    result = (0, 1)  # identity
    base = P
    while n > 0:
        if n & 1:
            result = clock_mul(result, base, p)
        base = clock_mul(base, base, p)
        n >>= 1
    return result
```

### analysis: Clock Group DLP via Pohlig-Hellman (LACTF 2026) (implementation 2)

Apply the documented clock group dlp via pohlig-hellman (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Given points on the curve, p divides (x^2 + y^2 - 1)
from math import gcd
from functools import reduce
vals = [x**2 + y**2 - 1 for x, y in known_points]
p = reduce(gcd, vals)
# May need to remove small factors
```

### analysis: Clock Group DLP via Pohlig-Hellman (LACTF 2026) (implementation 3)

Apply the documented clock group dlp via pohlig-hellman (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# 1. Recover p from points: gcd(x^2 + y^2 - 1) across known points
# 2. Factor p+1 into small primes
# 3. Pohlig-Hellman: solve DLP in each small subgroup, CRT combine
# 4. Compute shared secret, derive AES key (e.g., via MD5)
```

### analysis: Recognize Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026)

(the-clock): Diffie-Hellman on the unit circle group.

### exploitation: Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026)

Apply the documented clock group (x^2+y^2=1 mod p) dlp (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Group law: (x1,y1) * (x2,y2) = (x1*y2 + y1*x2, y1*y2 - x1*x2)
# Identity: (0, 1)
# Inverse of (x, y): (-x, y)
# Group order: p + 1 (NOT p - 1!)

def clock_mul(P, Q, p):
    x1, y1 = P
    x2, y2 = Q
    return ((x1*y2 + y1*x2) % p, (y1*y2 - x1*x2) % p)

def clock_pow(P, n, p):
    result = (0, 1)  # identity
    base = P
    while n > 0:
        if n & 1:
            result = clock_mul(result, base, p)
        base = clock_mul(base, base, p)
        n >>= 1
    return result
```

### analysis: Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026) (implementation 2)

Apply the documented clock group (x^2+y^2=1 mod p) dlp (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Given points on the curve, p divides (x^2 + y^2 - 1)
from math import gcd
from functools import reduce
vals = [x**2 + y**2 - 1 for x, y in known_points]
p = reduce(gcd, vals)
# May need to remove small factors
```

### analysis: Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026) (implementation 3)

Apply the documented clock group (x^2+y^2=1 mod p) dlp (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
order = p + 1
factors = factor(order)
# Standard Pohlig-Hellman in the clock group
# Solve d in each prime-power subgroup, CRT combine
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#clock-group-dlp-via-pohlig-hellman-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#clock-group-x2y21-mod-p-dlp-lactf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
