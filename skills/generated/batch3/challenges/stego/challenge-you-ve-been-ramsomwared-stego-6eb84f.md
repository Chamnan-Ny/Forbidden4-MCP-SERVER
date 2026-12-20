---
id: challenge-you-ve-been-ramsomwared-stego-6eb84f
name: You've Been Ramsomwared (stego)
description: DEADFACE is taunting GlitterCo with their latest ransomware attack. According to our intel, the attackers like to leave a calling card in their attacks. If we can figure out which DEADFACE actor executed this attack, we might be able to figure out a way around paying. Can you find anything in this screenshot that might point to which attacker ran this ransomware attack? You are given a png file.
category: stego
triggers: [you ve been ramsomwared stego, general, 2023 deadface ctf, been, ramsomwared, stego]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-59b124204f90
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# You've Been Ramsomwared (stego)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-59b124204f90.json` (`TECH-5C233DE8A7594CF7`)
**Source validation:** `imported`

## When to use

- You've Been Ramsomwared (stego)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

Did all of the usual stego tools and found nothing interesting. Loaded the file into Aperi Solve and found a bunch of binary numbers at the bottom of the photo. Converts to This ransomware brought to you by mirveal.

**Expected:** 01010100 01101000 01101001 01110011 00100000 01110010 01100001 01101110 01110011 01101111 01101101 01110111 01100001 01110010 01100101 00100000 01100010 01110010 01101111 01110101 01100111 01101000 01110100 00100000 01110100 01101111 00100000 01111001 01101111 01110101 00100000 01100010 01111001 00100000 01101101 01101001 01110010 01110110 01100101 01100001 01101100 00101110

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
