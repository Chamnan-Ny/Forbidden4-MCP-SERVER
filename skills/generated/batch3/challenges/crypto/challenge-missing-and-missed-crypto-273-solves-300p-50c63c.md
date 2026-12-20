---
id: challenge-missing-and-missed-crypto-273-solves-300p-50c63c
name: Missing and Missed (crypto, 273 solves, 300p)
description: We are given ciphertext to decode: [>+>+++>+++++++>++++++++++>>>++++++++++++.-.------------.+++++++++++++++++.--------------.+++++++++++++++++++++.------.++.----.---.-----------------.>+++++++++.>---------.++++++++++++++++++++++++.>---------.>---------------.>.+++++++.>++++++++.+++++++++++++++.
category: crypto
triggers: [missing and missed crypto 273 solves 300p, general, 2023 pointer overflow, missing, missed, crypto, solves]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-8b16c6deac4c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Missing and Missed (crypto, 273 solves, 300p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-8b16c6deac4c.json` (`TECH-C94B839D42CF3D08`)
**Source validation:** `imported`

## When to use

- Missing and Missed (crypto, 273 solves, 300p)
- general
- 2023 Pointer Overflow

## Steps

### 1. Task analysis

We are given ciphertext to decode: [>+>+++>+++++++>++++++++++>>>++++++++++++.-.------------.+++++++++++++++++.--------------.+++++++++++++++++++++.------.++.----.---.-----------------.>+++++++++.>---------.++++++++++++++++++++++++.>---------.>---------------.>.+++++++.>++++++++.+++++++++++++++.

### 2. Solution

I recognize the ciphertext from a previous CTF as the BrainFuck language. Using dcode.fr we find our flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
