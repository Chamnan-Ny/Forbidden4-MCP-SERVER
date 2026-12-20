---
id: challenge-coin-code-crypto-a0bbcd
name: Coin Code (crypto)
description: We found this image of a coin that belongs to a member of DEADFACE. The image has something to do with the encoded message. We believe the message indicates who this DEADFACE actor wants to target next. Figure out who the target is. Submit the flag as <REDACTED_FLAG> (e.g., <REDACTED_FLAG>) The encoded message reads: Fwpl lsjywl xgj ew oadd tw Smjgjs Hzsjes.
category: crypto
triggers: [coin code crypto, general, 2023 deadface ctf, coin, code, crypto]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-09ad2a7f8f1f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Coin Code (crypto)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-09ad2a7f8f1f.json` (`TECH-3B775254F6F92527`)
**Source validation:** `imported`

## When to use

- Coin Code (crypto)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

Convert the encoded message in CyberChef using ROT Brute Force to get: Next target for me will be Aurora Pharma

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
