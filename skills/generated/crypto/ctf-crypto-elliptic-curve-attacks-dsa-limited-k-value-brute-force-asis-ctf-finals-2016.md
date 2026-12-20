---
id: ctf-crypto-elliptic-curve-attacks-dsa-limited-k-value-brute-force-asis-ctf-finals-2016
name: CTF Crypto - Elliptic Curve Attacks - DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)
description: DSA implementation generates k from a restricted space (e.g., only 1024 possibilities). Given multiple signatures, brute-force k values and solve for the private key.
category: crypto
triggers: [dsa limited k-value brute force asis ctf finals 2016, general, crypto, ctf, elliptic, curve, attacks, dsa, limited, k-value]
tools: [python, radare2, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-dsa-limited-k-value-brute
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Elliptic Curve Attacks - DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-elliptic-curve-attacks-dsa-limited-k-value-brute-force-asis-ctf-finals-20-9c1c40a.json` (`TECH-CDEFB43D97BAB352`)
**Source validation:** `tested`

## When to use

- DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)
- general
- crypto

## Steps

### 1. Recognize DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

DSA implementation generates k from a restricted space (e.g., only 1024 possibilities). Given multiple signatures, brute-force k values and solve for the private key.

### 2. DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

Apply the documented dsa limited k-value brute force (asis ctf finals 2016) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

def recover_dsa_key(signatures, q, g, p):
    """Recover DSA private key when k has limited possible values"""
    (r1, s1, h1), (r2, s2, h2) = signatures[0], signatures[1]

    # From DSA: s = k^-1 * (h + x*r) mod q, so x*r = k*s - h and
    # x = (k*s - h) * r^-1 mod q -- per signature, no linear system needed.
    for k1 in range(1, 1024):
        # Verify: r1 == (g^k1 mod p) mod q -- only depends on k1, so hoist it
        # out of the inner loop instead of re-running a modexp per (k1, k2).
        if pow(g, k1, p) % q != r1:
            continue
        x = ((k1 * s1 - h1) * pow(r1, -1, q)) % q  # stdlib pow; inverse() fallback
        # Confirm against the second signature before returning
        k2 = (h2 + x * r2) * pow(s2, -1, q) % q
        if pow(g, k2, p) % q == r2:
            return x
    return None
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
