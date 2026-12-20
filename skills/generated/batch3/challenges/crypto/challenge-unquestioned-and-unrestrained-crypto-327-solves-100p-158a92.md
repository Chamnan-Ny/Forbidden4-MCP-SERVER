---
id: challenge-unquestioned-and-unrestrained-crypto-327-solves-100p-158a92
name: Unquestioned and Unrestrained (crypto, 327 solves, 100p)
description: We are given ciphertext to decode: cG9jdGZ7dXdzcF80MTFfeTB1Ml84NDUzXzQyM184MzEwbjlfNzBfdTV9
category: crypto
triggers: [unquestioned and unrestrained crypto 327 solves 100p, general, 2023 pointer overflow, unquestioned, unrestrained, crypto, solves]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-cb64d98c5b4b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Unquestioned and Unrestrained (crypto, 327 solves, 100p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-cb64d98c5b4b.json` (`TECH-069D44CC15ED3523`)
**Source validation:** `imported`

## When to use

- Unquestioned and Unrestrained (crypto, 327 solves, 100p)
- general
- 2023 Pointer Overflow

## Steps

### 1. Task analysis

We are given ciphertext to decode: cG9jdGZ7dXdzcF80MTFfeTB1Ml84NDUzXzQyM184MzEwbjlfNzBfdTV9

### 2. Solution

The ciphertext looks like base64. We put it into Cyberchef Online and find our flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
