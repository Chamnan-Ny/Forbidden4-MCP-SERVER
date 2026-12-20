---
id: challenge-pwn-asm-bf15e6
name: Pwn asm
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: pwn
triggers: [pwn asm, shellcode, unknown, pwn, asm]
tools: [python, pwntools, gdb, checksec, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-362d03318a33
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pwn asm

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-362d03318a33.json` (`TECH-AD1CA1F03EF29FB4`)
**Source validation:** `imported`

## When to use

- Pwn asm
- shellcode
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
pip3 install pwntools
```

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: pwn asm "jmp esp" pwn asm -i

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: pwn checksec

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** pwn cyclic 3000 pwn cyclic -l faad

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** pwn debug --exec /bin/bash pwn debug --pid 1234 pwn debug --process bash

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: pwn disablenx

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
