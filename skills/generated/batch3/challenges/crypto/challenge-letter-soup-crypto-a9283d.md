---
id: challenge-letter-soup-crypto-a9283d
name: Letter Soup (crypto)
description: We believe we have ran into one of the newest members of DEADFACE while they were waiting for the train. The member seemed to have gotten spooked and stood up suddenly to jump on the train right before the doors shut. They seemed to have gotten away, but dropped this innocent looking word search. I believe this member might be actually a courier for DEADFACE. Let’s solve the word search to decode the mystery message. We believe the message might tell us their next move. Submit the flag as <REDACTED_FLAG> (e.g., <REDACTED_FLAG> You are given a word search puzzle to solve
category: crypto
triggers: [letter soup crypto, general, 2023 deadface ctf, letter, soup, crypto]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-d3c9faf2e3e7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Letter Soup (crypto)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-d3c9faf2e3e7.json` (`TECH-B002B34C98225F61`)
**Source validation:** `imported`

## When to use

- Letter Soup (crypto)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

Find the words and use the left over letters to figure out the flag. MSHNHZISHJRMLHAOLYZZOPULPUAOLZBU Tried CyberChef Rot Brute Force and got flagasblackfeathersshineinthesun which is not the flag, lower or upper case. Just needed to reformat to flag standard.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
