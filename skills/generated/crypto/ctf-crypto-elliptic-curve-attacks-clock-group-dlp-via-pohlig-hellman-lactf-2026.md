---
id: ctf-crypto-elliptic-curve-attacks-clock-group-dlp-via-pohlig-hellman-lactf-2026
name: CTF Crypto - Elliptic Curve Attacks - Clock Group DLP via Pohlig-Hellman (LACTF 2026)
description: (the-clock): Diffie-Hellman on unit circle group: x^2 + y^2 = 1 (mod p).
category: crypto
triggers: [clock group dlp via pohlig-hellman lactf 2026, aes, crypto, ctf, elliptic, curve, attacks, clock, group, dlp]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-clock-group-dlp-via-pohli
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Elliptic Curve Attacks - Clock Group DLP via Pohlig-Hellman (LACTF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-clock-group-dlp-via-pohlig-hellman-lactf-2026-fbf3942.json` (`TECH-AF856DEC702C5B4C`)
**Source validation:** `tested`

## When to use

- Clock Group DLP via Pohlig-Hellman (LACTF 2026)
- aes
- crypto

## Steps

### 1. Recognize Clock Group DLP via Pohlig-Hellman (LACTF 2026)

(the-clock): Diffie-Hellman on unit circle group: x^2 + y^2 = 1 (mod p).

### 2. Clock Group DLP via Pohlig-Hellman (LACTF 2026)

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

### 3. Clock Group DLP via Pohlig-Hellman (LACTF 2026) (implementation 2)

Apply the documented clock group dlp via pohlig-hellman (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Given points on the curve, p divides (x^2 + y^2 - 1)
from math import gcd
from functools import reduce
vals = [x**2 + y**2 - 1 for x, y in known_points]
p = reduce(gcd, vals)
# May need to remove small factors
```

### 4. Clock Group DLP via Pohlig-Hellman (LACTF 2026) (implementation 3)

Apply the documented clock group dlp via pohlig-hellman (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# 1. Recover p from points: gcd(x^2 + y^2 - 1) across known points
# 2. Factor p+1 into small primes
# 3. Pohlig-Hellman: solve DLP in each small subgroup, CRT combine
# 4. Compute shared secret, derive AES key (e.g., via MD5)
```

### 5. Recognize Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026)

(the-clock): Diffie-Hellman on the unit circle group.

### 6. Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026)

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

### 7. Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026) (implementation 2)

Apply the documented clock group (x^2+y^2=1 mod p) dlp (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Given points on the curve, p divides (x^2 + y^2 - 1)
from math import gcd
from functools import reduce
vals = [x**2 + y**2 - 1 for x, y in known_points]
p = reduce(gcd, vals)
# May need to remove small factors
```

### 8. Clock Group (x^2+y^2=1 mod p) DLP (LACTF 2026) (implementation 3)

Apply the documented clock group (x^2+y^2=1 mod p) dlp (lactf 2026) technique with challenge-specific parameters and inspect the result.

```python
order = p + 1
factors = factor(order)
# Standard Pohlig-Hellman in the clock group
# Solve d in each prime-power subgroup, CRT combine
```

## Placeholders to review

`DLP`, `CRT`, `NOT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
