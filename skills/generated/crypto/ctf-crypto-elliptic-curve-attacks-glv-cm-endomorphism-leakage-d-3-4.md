---
id: ctf-crypto-elliptic-curve-attacks-glv-cm-endomorphism-leakage-d-3-4
name: CTF Crypto - Elliptic Curve Attacks - GLV / CM Endomorphism Leakage (d=-3/-4)
description: Curve has CM discriminant d = -3 (j=0, a=0, y^2=x^3+b, sextic twists, E: y^2=x^3+b has p ≡ 1 mod 3 gives endomorphism phi: (x,y)->(zeta*x, y)) or d=-4 (j=1728, a=..., y^2=x^3+a*x, quartic twists, phi: (x,y)->(-x, i*y) when p ≡ 1 mod 4). GLV uses phi to decompose scalar: kP = k1*P + k2*phi(P) with |k1|,|k2| ~ sqrt(n).
category: crypto
triggers: [glv cm endomorphism leakage d -3 -4, lattice, crypto, ctf, elliptic, curve, attacks, glv, endomorphism, leakage]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-glv-cm-endomorphism-leaka
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Elliptic Curve Attacks - GLV / CM Endomorphism Leakage (d=-3/-4)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-glv-cm-endomorphism-leakage-d-3-4-2de3a58.json` (`TECH-2182D53C3E6A9B55`)
**Source validation:** `tested`

## When to use

- GLV / CM Endomorphism Leakage (d=-3/-4)
- lattice
- crypto

## Steps

### 1. Recognize GLV / CM Endomorphism Leakage (d=-3/-4)

Curve has CM discriminant d = -3 (j=0, a=0, y^2=x^3+b, sextic twists, E: y^2=x^3+b has p ≡ 1 mod 3 gives endomorphism phi: (x,y)->(zeta*x, y)) or d=-4 (j=1728, a=..., y^2=x^3+a*x, quartic twists, phi: (x,y)->(-x, i*y) when p ≡ 1 mod 4). GLV uses phi to decompose scalar: kP = k1*P + k2*phi(P) with |k1|,|k2| ~ sqrt(n).

### 2. GLV / CM Endomorphism Leakage (d=-3/-4)

Apply the documented glv / cm endomorphism leakage (d=-3/-4) technique with challenge-specific parameters and inspect the result.

```python
def has_glv_endomorphism(p, a, b):
    # j=0 => d=-3, j=1728 => d=-4
    if a == 0 and b != 0:
        # y^2 = x^3 + b, j=0
        return p % 3 == 1, "-3 (j=0, sextic)"
    if b == 0 and a != 0:
        # y^2 = x^3 + a*x, j=1728
        return p % 4 == 1, "-4 (j=1728, quartic)"
    # generic: compute j
    j = 1728 * (4*a**3) * pow(4*a**3 + 27*b*b, -1, p) % p if (4*a**3+27*b*b)%p!=0 else None
    if j == 0:
        return True, "-3"
    if j == 1728 % p:
        return True, "-4"
    return False, None
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
