---
id: challenge-powerview-e7ec88
name: powerview
description: Public write-up for powerview.
category: pwn
triggers: [powerview, general, unknown]
tools: [john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-46565c0178c1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# powerview

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-46565c0178c1.json` (`TECH-2C1E524103B88D65`)
**Source validation:** `imported`

## When to use

- powerview
- general
- Unknown

## Steps

### 1. Enabling PowerView on PowerShell

To start PowerView

```bash
Import-Module .\PowerView.ps1
```

### 2. Enabling PowerView on PowerShell (command 2)

To start PowerView

```bash
. .\PowerView.ps1
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
