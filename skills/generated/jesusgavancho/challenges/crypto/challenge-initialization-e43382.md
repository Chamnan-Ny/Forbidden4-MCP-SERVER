---
id: challenge-initialization-e43382
name: Initialization
description: Public ctf 11 write-up for Initialization.
category: crypto
triggers: [initialization, aes, ctf 11]
tools: [python, pwntools, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-d7f3750100ac
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Initialization

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-d7f3750100ac.json` (`TECH-C84E5AF5A163AD81`)
**Source validation:** `imported`

## When to use

- Initialization
- aes
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 看起来就是实现了一个 AES 加密逻辑，尝试编写解密脚本

### 3. Documented command 3

Run the documented command 3 and inspect its output.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
