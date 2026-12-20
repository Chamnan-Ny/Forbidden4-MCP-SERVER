---
id: ctf-crypto-classic-ciphers-nihilist-cipher-double-crib-key-recovery-security-fest-ctf-2018
name: CTF Crypto - Classic Ciphers - Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)
description: (Mission Impossible): Nihilist cipher encrypts via Polybius square lookup + additive numeric key. Each plaintext letter becomes a two-digit Polybius coordinate, then the key's digit stream is added to produce ciphertext digits.
category: crypto
triggers: [nihilist cipher double-crib key recovery security fest ctf 2, general, crypto, ctf, classic, ciphers, nihilist, cipher, double-crib, key]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-nihilist-cipher-double-crib-key
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-nihilist-cipher-double-crib-key.json` (`TECH-D4C15766E90BC2EB`)
**Source validation:** `tested`

## When to use

- Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)
- general
- crypto

## Steps

### 1. Recognize Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

(Mission Impossible): Nihilist cipher encrypts via Polybius square lookup + additive numeric key. Each plaintext letter becomes a two-digit Polybius coordinate, then the key's digit stream is added to produce ciphertext digits.

### 2. Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

Apply the documented nihilist cipher double-crib key recovery (security fest ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
# For each pair of key digits (k1, k2) in 1..9:
#   for each ciphertext two-digit group:
#     plain = ((c1 - k1) % 10, (c2 - k2) % 10)
#     if plain[0] not in 1..5 or plain[1] not in 1..5: reject
#   otherwise test frequency (most common letter => 'e') and look up Polybius
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
