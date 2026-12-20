---
id: challenge-with-desperation-and-need-cracking-16-solves-300p-67c657
name: With Desperation and Need (cracking, 16 solves, 300p)
description: We need to figure out what the VeraCrypt file extension is and crack the password using the wordlist rockyou.txt.
category: misc
triggers: [with desperation and need cracking 16 solves 300p, general, 2023 pointer overflow, desperation, need, cracking, solves]
tools: [file, hashcat]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-b15e080c4d1d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# With Desperation and Need (cracking, 16 solves, 300p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-b15e080c4d1d.json` (`TECH-3D17BB2CE2123009`)
**Source validation:** `imported`

## When to use

- With Desperation and Need (cracking, 16 solves, 300p)
- general
- 2023 Pointer Overflow

## Steps

### 1. Task analysis

We need to figure out what the VeraCrypt file extension is and crack the password using the wordlist rockyou.txt.

### 2. Solution

The VeraCrypt file extension is .hs so we change the file to crack3.hs. "The hint in the description tells us: "The password is alphanumeric (A-Z, a-z, 0-9), contains no special characters, and the first three characters are gUn" Using the hint we grep the rockyou.txt file to crack.txt to use with hashcat. grep "^[A-Za-z0-9]" rockyou.txt > crack.txt We get lucky and only one password matches the hint given gUnGNmZg6E6x0k1RgrkS. No need to crack with hashcat. Download a Veracrypt Viewer to open t

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
