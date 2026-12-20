---
id: challenge-hmac-34188f
name: hmac
description: If you don’t have hmac256 command, you need to install the package.
category: pwn
triggers: [hmac, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-84b9dbe75f75
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# hmac

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-84b9dbe75f75.json` (`TECH-8032D33477BF5AD8`)
**Source validation:** `imported`

## When to use

- hmac
- general
- Unknown

## Steps

### 1. Install HMAC Commands

If you don’t have hmac256 command, you need to install the package.

```bash
# In debian
sudo apt install libgcrypt20-dev
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
