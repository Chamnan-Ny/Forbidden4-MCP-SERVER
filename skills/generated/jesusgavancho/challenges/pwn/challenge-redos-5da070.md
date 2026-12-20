---
id: challenge-redos-5da070
name: redos
description: If a target website validates user input with the above vulnerable Regex, we may be able to compromise the target system by the following malicious input:
category: pwn
triggers: [redos, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-43e0cf11815f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# redos

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-43e0cf11815f.json` (`TECH-E1AA6D8A5DBDA27B`)
**Source validation:** `imported`

## When to use

- redos
- general
- Unknown

## Steps

### 1. Malicious Input

If a target website validates user input with the above vulnerable Regex, we may be able to compromise the target system by the following malicious input:

```bash
aaaaaaaaaaaaaaaaaaaaaaaa!
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
