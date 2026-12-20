---
id: challenge-pgp-45494b
name: pgp
description: First off, you need to format the private key to make the John to recognize it. Crack the passphrase using John the Ripper.
category: pwn
triggers: [pgp, general, unknown]
tools: [john]
artifacts: [.key, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-20ca1a7e819d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pgp

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-20ca1a7e819d.json` (`TECH-71204F5C668365D5`)
**Source validation:** `imported`

## When to use

- pgp
- general
- Unknown

## Steps

### 1. Decrypt

First off, you need to format the private key to make the John to recognize it. Crack the passphrase using John the Ripper.

```bash
gpg2john private.key > hash.txt
```

### 2. Decrypt (command 2)

First off, you need to format the private key to make the John to recognize it. Crack the passphrase using John the Ripper.

```bash
john --wordlist=wordlist.txt hash.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
