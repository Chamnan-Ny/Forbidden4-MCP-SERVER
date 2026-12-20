---
id: challenge-kerberos-tgt-cracking-9f22e6
name: kerberos tgt cracking
description: First convert the TGT to the hash which can be cracked by John The Ripper. Then crack.
category: pwn
triggers: [kerberos tgt cracking, general, unknown, kerberos, tgt, cracking]
tools: [john]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-2cac10c087d4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# kerberos tgt cracking

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-2cac10c087d4.json` (`TECH-B04308E997B3CBB5`)
**Source validation:** `imported`

## When to use

- kerberos tgt cracking
- general
- Unknown

## Steps

### 1. Crack TGT

First convert the TGT to the hash which can be cracked by John The Ripper. Then crack.

```bash
kirbi2john tgt.kirbi > hash.txt
# or
python2 /usr/share/john/kirbi2john.py tgt.kirbi > hash.txt
```

### 2. Crack TGT (command 2)

First convert the TGT to the hash which can be cracked by John The Ripper. Then crack.

```bash
john --wordlist=wordlist.txt hash.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
