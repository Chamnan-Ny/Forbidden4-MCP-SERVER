---
id: challenge-outlook-reminder-privilege-escalation-741a93
name: outlook reminder privilege escalation
description: To carry out this attack, the OutlookSpy is required. So please install it before proceeding.
category: pwn
triggers: [outlook reminder privilege escalation, general, unknown, outlook, reminder, privilege, escalation]
tools: [responder]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-81686102d840
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# outlook reminder privilege escalation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-81686102d840.json` (`TECH-23A6B5BAC50CDB83`)
**Source validation:** `imported`

## When to use

- outlook reminder privilege escalation
- general
- Unknown

## Steps

### 1. 1. Start Responder

First off, start responder in our local machine to capture NetNTLM authentication.

```bash
# -I: Interface (eth0, tun0, etc.)
responder -I tun0
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
