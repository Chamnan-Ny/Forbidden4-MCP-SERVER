---
id: challenge-b1tz-and-b0tz-crypto-3a6271
name: B1Tz and B0tZ (crypto)
description: Yet another message was left at the scene. Perhaps they think they are giving us a lesson…either way report back to us what this says, but dont give us guesses! Make sure you check your work! You are given a file named msg.txt that contains binary
category: crypto
triggers: [b1tz and b0tz crypto, general, 2023 deadface ctf, b1tz, b0tz, crypto]
tools: [file, cyberchef]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-2f73e5c41ddd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# B1Tz and B0tZ (crypto)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-2f73e5c41ddd.json` (`TECH-96675CE6D784458D`)
**Source validation:** `imported`

## When to use

- B1Tz and B0tZ (crypto)
- general
- 2023 Deadface CTF

## Steps

### 1. Introduction

Yet another message was left at the scene. Perhaps they think they are giving us a lesson…either way report back to us what this says, but dont give us guesses! Make sure you check your work! You are given a file named msg.txt that contains binary

**Expected:** 01100100 01101111 01101110 01110100 00100000 01100110 01101111 01110010 01100111 01100101 01110100 00100000 01110100 01101000 01100101 00100000 01100010 01100001 01110011 01101001 01100011 01110011 00100001 00100000 01100010 01110101 01110100 00100000 01111001 01101111 01110101 00100000 01100100 01101001 01100100 01100100 01101110 01110100 00100000 01110100 01101000 01101001 01101110 01101011 00100000 01101001 01110100 00100000 01110111 01101111 01110101 01101100 01100100 00100000 01100010 01100

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
