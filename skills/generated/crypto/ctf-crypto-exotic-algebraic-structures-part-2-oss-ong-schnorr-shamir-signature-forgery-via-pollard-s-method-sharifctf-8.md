---
id: ctf-crypto-exotic-algebraic-structures-part-2-oss-ong-schnorr-shamir-signature-forgery-via-pollard-s-method-sharifctf-8
name: CTF Crypto - Exotic Algebraic Structures (Part 2) - OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)
description: Given two valid OSS signatures, forge a signature for the product of their messages using Pollard's composition formula:
category: crypto
triggers: [oss ong-schnorr-shamir signature forgery via pollard s metho, general, crypto, ctf, exotic, algebraic, structures, part, oss, ong-schnorr-shamir]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-p-oss-ong-schnorr-sh
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Exotic Algebraic Structures (Part 2) - OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-p-oss-ong-schnorr-shamir-signature-forgery-via-polla-e74590a.json` (`TECH-844D85FE6865B986`)
**Source validation:** `tested`

## When to use

- OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)
- general
- crypto

## Steps

### 1. Recognize OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

Given two valid OSS signatures, forge a signature for the product of their messages using Pollard's composition formula:

### 2. OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

Apply the documented oss (ong-schnorr-shamir) signature forgery via pollard's method (sharifctf 8) technique with challenge-specific parameters and inspect the result.

```python
# OSS signature: (x, y) valid for message m if x^2 + k*y^2 = m (mod n)
# Pollard's forgery for m1*m2:
def forge_product(x1, y1, x2, y2, k, n):
    X = (x1*x2 + k*y1*y2) % n
    Y = (x1*y2 - x2*y1) % n
    return X, Y
# (X, Y) is a valid signature for m1*m2 mod n
```

## Placeholders to review

`OSS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
