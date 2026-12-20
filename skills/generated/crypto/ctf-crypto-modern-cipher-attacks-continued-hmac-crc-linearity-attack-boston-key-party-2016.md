---
id: ctf-crypto-modern-cipher-attacks-continued-hmac-crc-linearity-attack-boston-key-party-2016
name: CTF Crypto - Modern Cipher Attacks (Continued) - HMAC-CRC Linearity Attack (Boston Key Party 2016)
description: HMAC constructed with CRC as the hash function is completely broken because CRC is linear over GF(2). The key is directly recoverable from a single message-MAC pair via polynomial arithmetic over GF(2^64).
category: crypto
triggers: [hmac-crc linearity attack boston key party 2016, xor, crypto, ctf, modern, cipher, attacks, continued, hmac-crc, linearity]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-hmac-crc-linearity
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks (Continued) - HMAC-CRC Linearity Attack (Boston Key Party 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-hmac-crc-linearity-attack-boston-key-party-2016-248d3b0.json` (`TECH-59E060ED04928024`)
**Source validation:** `tested`

## When to use

- HMAC-CRC Linearity Attack (Boston Key Party 2016)
- xor
- crypto

## Steps

### 1. Recognize HMAC-CRC Linearity Attack (Boston Key Party 2016)

HMAC constructed with CRC as the hash function is completely broken because CRC is linear over GF(2). The key is directly recoverable from a single message-MAC pair via polynomial arithmetic over GF(2^64).

### 2. HMAC-CRC Linearity Attack (Boston Key Party 2016)

Apply the documented hmac-crc linearity attack (boston key party 2016) technique with challenge-specific parameters and inspect the result.

```python
# CRC is linear: CRC(a XOR b) = CRC(a) XOR CRC(b)
# HMAC-CRC(key, msg) = CRC(key_opad || CRC(key_ipad || msg))
# Rewrite as polynomial in GF(2): K = known_terms * inverse(x^(128+M) + x^128) mod CRC_POLY
```

## Placeholders to review

`CRC`, `CRC_POLY`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
