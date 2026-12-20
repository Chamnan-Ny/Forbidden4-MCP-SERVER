---
id: ctf-crypto-exotic-algebraic-structures-elgamal-universal-re-encryption-sharif-ctf-2016
name: CTF Crypto - Exotic Algebraic Structures - ElGamal Universal Re-encryption (Sharif CTF 2016)
description: Given an ElGamal-like ciphertext tuple (a, b, c, d) = (g^r, h^r, g^s, m*h^s), produce a different valid ciphertext decrypting to the same message without knowing the private key:
category: crypto
triggers: [elgamal universal re-encryption sharif ctf 2016, general, crypto, ctf, exotic, algebraic, structures, elgamal, universal, re-encryption]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-elgamal-universal-re
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Exotic Algebraic Structures - ElGamal Universal Re-encryption (Sharif CTF 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-elgamal-universal-re-encryption-sharif-ctf-2016-975938d.json` (`TECH-568CE5CE7577E202`)
**Source validation:** `tested`

## When to use

- ElGamal Universal Re-encryption (Sharif CTF 2016)
- general
- crypto

## Steps

### 1. Recognize ElGamal Universal Re-encryption (Sharif CTF 2016)

Given an ElGamal-like ciphertext tuple (a, b, c, d) = (g^r, h^r, g^s, m*h^s), produce a different valid ciphertext decrypting to the same message without knowing the private key:

### 2. ElGamal Universal Re-encryption (Sharif CTF 2016)

Apply the documented elgamal universal re-encryption (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
def reencrypt(a, b, c, d, p):
    return [
        (a * a) % p,    # g^(2r)
        (b * b) % p,    # h^(2r)
        (a * c) % p,    # g^(r+s)
        (d * b) % p     # m*h^(r+s)
    ]
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
