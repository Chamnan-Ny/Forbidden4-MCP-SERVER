---
id: challenge-hash-length-extension-attack-045c4b
name: Hash Length Extension Attack
description: Imagine a server which is signing some data by appending a secret to some known clear text data and then hashing that data. If you know: The length of the secret (this can be also bruteforced from a given length range) The clear text data The algorithm (and it's vulnerable to this attack) The padding is known Usually a default one is used, so if the other 3 requirements are met, this also is The padding vary depending on the length of the secret+data, that's why the length of the secret is needed Then, it's possible for an attacker to append data and generate a valid signature for the previous
category: stego
triggers: [hash length extension attack, general, unknown, hash, length, extension, attack]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-2910b47ecc12
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Hash Length Extension Attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-2910b47ecc12.json` (`TECH-8AD533FECF7FB007`)
**Source validation:** `imported`

## When to use

- Hash Length Extension Attack
- general
- Unknown

## Steps

### 1. Summary of the attack

Imagine a server which is signing some data by appending a secret to some known clear text data and then hashing that data. If you know: The length of the secret (this can be also bruteforced from a given length range) The clear text data The algorithm (and it's vulnerable to this attack) The padding is known Usually a default one is used, so if the other 3 requirements are met, this also is The padding vary depending on the length of the secret+data, that's why the length of the secret is neede

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
