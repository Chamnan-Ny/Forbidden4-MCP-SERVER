---
id: challenge-rauth-aa93e8
name: RAuth
description: Public ctf 11 write-up for RAuth.
category: reverse
triggers: [rauth, general, ctf 11]
tools: [netcat]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-8d9717639e76
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# RAuth

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-8d9717639e76.json` (`TECH-61C60DF224FE307C`)
**Source validation:** `imported`

## When to use

- RAuth
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [vdso]:00007F48B7B22560 global salsa20_7F48B7B22560 $c0 b'expand 32-byte k'

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
┌──(randark㉿kali)-[~/tmp]
└─$ nc {target_ip} 47521
Welcome to secure login portal!
Enter the password to access the system:
TheCrucialRustEngineering@2021;)
Successfully Authenticated
Flag: "<REDACTED_FLAG>"
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: <REDACTED_FLAG>

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
