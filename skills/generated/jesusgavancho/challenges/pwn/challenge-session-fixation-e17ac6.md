---
id: challenge-session-fixation-e17ac6
name: session fixation
description: An attacker need to login to a legitimate website then get the session value.
category: pwn
triggers: [session fixation, general, unknown, session, fixation]
tools: [wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-f7ad5274b1e5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# session fixation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-f7ad5274b1e5.json` (`TECH-0E7594D80CA5CF48`)
**Source validation:** `imported`

## When to use

- session fixation
- general
- Unknown

## Steps

### 1. 1. Attacker Logins Website to Get the Session

An attacker need to login to a legitimate website then get the session value.

```bash
Cookie: sessid=abcdef
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
