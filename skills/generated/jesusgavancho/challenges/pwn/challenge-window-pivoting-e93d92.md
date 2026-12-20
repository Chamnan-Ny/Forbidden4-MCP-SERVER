---
id: challenge-window-pivoting-e93d92
name: window pivoting
description: After entering the target server, enumerate and search other networks.
category: pwn
triggers: [window pivoting, general, unknown, window, pivoting]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-6c00b321e82c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# window pivoting

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-6c00b321e82c.json` (`TECH-8AA2BECCF457AAFB`)
**Source validation:** `imported`

## When to use

- window pivoting
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
arp.exe -a
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
Get-Content c:\Windows\System32\drivers\etc\hosts
ipconfig /all
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
