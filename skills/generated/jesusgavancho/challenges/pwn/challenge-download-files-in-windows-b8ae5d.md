---
id: challenge-download-files-in-windows-b8ae5d
name: download files in windows
description: We need to call powershell or powershell.exe command before actual command.
category: pwn
triggers: [download files in windows, general, unknown, download, files, windows]
tools: [wget]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-71815e013d8d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# download files in windows

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-71815e013d8d.json` (`TECH-7CC7F308994D0B8D`)
**Source validation:** `imported`

## When to use

- download files in windows
- general
- Unknown

## Steps

### 1. Command Prompt

We need to call powershell or powershell.exe command before actual command.

```bash
powershell wget https://example.com/hello.txt -o hello.txt
# or
powershell Invoke-WebRequest -Uri https://example.com/hello.txt -Outfile .\hello.txt
# or
powershell IWR -Uri https://example.com/hello.txt -Outfile .\hello.txt
```

## Placeholders to review

`IWR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
