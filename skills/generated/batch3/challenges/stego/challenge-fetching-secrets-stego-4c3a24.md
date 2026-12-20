---
id: challenge-fetching-secrets-stego-4c3a24
name: Fetching Secrets (stego)
description: This image was found on Ghost Town. Looks like one of DEADFACE’s newest members is new to steganography. See if you can find any hidden information in this image. Knowing information about the image may help to reveal the flag. You are given a .jpg file.
category: stego
triggers: [fetching secrets stego, general, 2023 deadface ctf, fetching, secrets, stego]
tools: [file]
artifacts: [.jpg, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-2d090cf75bd3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Fetching Secrets (stego)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-2d090cf75bd3.json` (`TECH-294F4ECEA9540A12`)
**Source validation:** `imported`

## When to use

- Fetching Secrets (stego)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

I tried all of the usual stego tools but haven't found anything. Did a little googling and ran across stegseek. stegseek cyberdog.jpg /usr/share/wordlists/rockyou.txt The password is kira

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
