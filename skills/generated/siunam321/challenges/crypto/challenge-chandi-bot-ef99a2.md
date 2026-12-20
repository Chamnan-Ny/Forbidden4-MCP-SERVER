---
id: challenge-chandi-bot-ef99a2
name: Chandi Bot
description: 1. Chandi Bot 1 2. Chandi Bot 2 3. Chandi Bot 3 4. Chandi Bot 4 5. Chandi Bot 5 6. Chandi Bot 6
category: crypto
triggers: [chandi bot, general, ritsec ctf 2023, chandi, bot]
tools: [wget, file, zsteg, git, dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-5272afb08d77
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Chandi Bot

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-5272afb08d77.json` (`TECH-E797B2068037E562`)
**Source validation:** `imported`

## When to use

- Chandi Bot
- general
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we need 3 commands: */balance to check how many point we have, /rps to play "Rock Paper Scissors" to gain points, /dad to gain 1 point, /buy-flag to buy flag for 10000 points* First, let's check our balance: We got 0 point. Then, gain 1 point by using /dad command: Next, use /rps to play "Rock Paper Scissors": Hmm... we can't wager 0 points... I wonder can we go negative points: Ohh!! We can! And we gain 1 point!! Let's use that logic vulnerbility to gain 9999999 points!! Boom

```bash
/rps choice:Rock wager:-9999999
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
