---
id: challenge-beat-me-0574f7
name: Beat me!
description: 101 solves / 50 points Difficulty: Medium Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [beat me, general, pwnme 2023 8 bits, beat]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-cde5012ea960
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Beat me!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-cde5012ea960.json` (`TECH-00AA762AACE98C75`)
**Source validation:** `imported`

## When to use

- Beat me!
- general
- PwnMe 2023 8 Bits

## Steps

### 1. Exploitation

At this point, I'm trying to control the score, so that the hashing for loop statement will generate the correct signature. Now, we can set a breakpoint when the hashing statement's function is invoked: Then, gain some points and end the game: As expected, we hit the breakpoint. Next, I noticed that the _0x359a29 variable's value is 2, which is the current game state's score. Hmm... Can I access that variable in the "Console" tab during the breakpoint?? Wait, I can? I never seen this before!! Th

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
