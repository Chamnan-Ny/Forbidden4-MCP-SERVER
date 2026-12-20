---
id: ctf-crypto-prng-attacks-ctf-era-techniques-ntp-poisoned-prng-state-leak-via-uuid-xor-ructfe-2018
name: CTF Crypto - PRNG Attacks (CTF-Era Techniques) - NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)
description: Server derives UUIDs as uuid = time ^ hash_state. Register a user with a custom NTP endpoint returning 0x00; the returned UUID now equals hash_state directly. Future UUIDs are predictable: target_uuid ^ hash_state = required_timestamp.
category: crypto
triggers: [ntp-poisoned prng state leak via uuid xor ructfe 2018, xor, crypto, ctf, prng, attacks, ctf-era, techniques, ntp-poisoned, state]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-prng-attacks-ctf-era-techniqu-ntp-poisoned-prng
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-prng-attacks-ctf-era-techniqu-ntp-poisoned-prng.json` (`TECH-EBD4EC1E5A6FD4E8`)
**Source validation:** `tested`

## When to use

- NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)
- xor
- crypto

## Steps

### 1. Recognize NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

Server derives UUIDs as uuid = time ^ hash_state. Register a user with a custom NTP endpoint returning 0x00; the returned UUID now equals hash_state directly. Future UUIDs are predictable: target_uuid ^ hash_state = required_timestamp.

### 2. NTP-Poisoned PRNG State Leak via UUID XOR (RuCTFe 2018)

Apply the documented ntp-poisoned prng state leak via uuid xor (ructfe 2018) technique with challenge-specific parameters and inspect the result.

```python
# 1. Point the server at attacker-controlled NTP that returns 0
# 2. Register; received UUID == internal state
# 3. For desired uuid, compute needed timestamp = uuid ^ state
# 4. Send the crafted timestamp and read the message
```

## Placeholders to review

`NTP`, `UUID`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
