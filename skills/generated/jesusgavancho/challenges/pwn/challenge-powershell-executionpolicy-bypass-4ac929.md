---
id: challenge-powershell-executionpolicy-bypass-4ac929
name: powershell executionpolicy bypass
description: By default, the ExecutionPolicy is set to Restricted. To bypass the restriction, run one of the following commands as Administrator privilege:
category: pwn
triggers: [powershell executionpolicy bypass, general, unknown, powershell, executionpolicy, bypass]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-8d2507879746
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# powershell executionpolicy bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-8d2507879746.json` (`TECH-6E39EBE5FFBFCECF`)
**Source validation:** `imported`

## When to use

- powershell executionpolicy bypass
- general
- Unknown

## Steps

### 1. Method 1. Set-ExecutionPolicy

By default, the ExecutionPolicy is set to Restricted. To bypass the restriction, run one of the following commands as Administrator privilege:

```bash
Get-ExecutionPolicy
# Restricted
```

### 2. Method 1. Set-ExecutionPolicy (command 2)

By default, the ExecutionPolicy is set to Restricted. To bypass the restriction, run one of the following commands as Administrator privilege:

```bash
Set-ExecutionPolicy Unrestricted
Set-ExecutionPolicy Bypass
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
