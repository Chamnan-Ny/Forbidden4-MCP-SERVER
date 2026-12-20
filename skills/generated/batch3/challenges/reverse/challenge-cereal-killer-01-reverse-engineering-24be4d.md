---
id: challenge-cereal-killer-01-reverse-engineering-24be4d
name: Cereal Killer 01 (reverse engineering)
description: How well do you know your DEADFACE hackers? Test your trivia knowledge of our beloved friends at our favorite hactivist collective! We’ll start with bumpyhassan. Even though he grates on TheZeal0t a bit, we find him to be absolutely ADORKABLE!!! Choose one of the binaries below to test your BH trivia knowledge. Enter the flag in the format: <REDACTED_FLAG>. You are given a binary file.
category: reverse
triggers: [cereal killer 01 reverse engineering, general, 2023 deadface ctf, cereal, killer, reverse, engineering]
tools: [strings, file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-12c82cc5277e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cereal Killer 01 (reverse engineering)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-12c82cc5277e.json` (`TECH-E5F79D302022EB9A`)
**Source validation:** `imported`

## When to use

- Cereal Killer 01 (reverse engineering)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

Run the binary to see what it does: Using strings on the binary we find an interesting string of text I&_9a%mx_tRmE4D3DmYw_9fbo6rd_aFcRbE,D.D>Y[!]!'!q I tried using CyberChef magic but got nothing. Looked at the code in dogbolt and found that the flag is shifted. We can take the ciphertext we found and remove every other letter to get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
