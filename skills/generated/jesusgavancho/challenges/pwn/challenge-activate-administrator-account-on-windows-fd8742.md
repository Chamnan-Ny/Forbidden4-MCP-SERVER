---
id: challenge-activate-administrator-account-on-windows-fd8742
name: activate administrator account on windows
description: Open PowerShell as Administrator. Now you can sign in to Administrator account. After that, you should disable Administrator account as below:
category: pwn
triggers: [activate administrator account on windows, general, unknown, activate, administrator, account, windows]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5e6d9ff2d320
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# activate administrator account on windows

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5e6d9ff2d320.json` (`TECH-FFB93FFE2CB5AF4B`)
**Source validation:** `imported`

## When to use

- activate administrator account on windows
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
net user administrator /active:yes
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
net user administrator /active:no
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
