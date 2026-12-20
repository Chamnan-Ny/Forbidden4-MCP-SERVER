---
id: ctf-crypto-advanced-mathematical-attacks-polynomial-arithmetic-in-gf-2-x
name: CTF Crypto - Advanced Mathematical Attacks - Polynomial Arithmetic in GF(2)[x]
description: Key operations for CTF crypto: Applications: CRT in GF(2)[x] for recovering secrets from polynomial remainders, Reed-Solomon-like error correction.
category: crypto
triggers: [polynomial arithmetic in gf 2 x, xor, crypto, ctf, advanced, mathematical, attacks, polynomial, arithmetic]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-advanced-mathematical-attacks-polynomial-arithme
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Advanced Mathematical Attacks - Polynomial Arithmetic in GF(2)[x]

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-advanced-mathematical-attacks-polynomial-arithmetic-in-gf-2-x-2ff489d.json` (`TECH-8D389EFC73A5DAB3`)
**Source validation:** `tested`

## When to use

- Polynomial Arithmetic in GF(2)[x]
- xor
- crypto

## Steps

### 1. Recognize Polynomial Arithmetic in GF(2)[x]

Key operations for CTF crypto: Applications: CRT in GF(2)[x] for recovering secrets from polynomial remainders, Reed-Solomon-like error correction.

### 2. Polynomial Arithmetic in GF(2)[x]

Apply the documented polynomial arithmetic in gf(2)[x] technique with challenge-specific parameters and inspect the result.

```python
def poly_add(a, b):
    """Addition in GF(2)[x] = XOR of coefficient integers."""
    return a ^ b

def poly_mul(a, b):
    """Carry-less multiplication in GF(2)[x]."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        a >= 1
    return result

def poly_divmod(a, b):
    """Division with remainder in GF(2)[x]."""
    if b == 0:
        raise ZeroDivisionError
    deg_a, deg_b = a.bit_length() - 1, b.bit_length() - 1
    q = 0
    while deg_a >= deg_b and a:
        shift = deg_a - deg_b
        q ^= (1 << shift)
        a ^= (b << shift)
        deg_a = a.bit_length() - 1
    return q, a  # quotient, remainder
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
