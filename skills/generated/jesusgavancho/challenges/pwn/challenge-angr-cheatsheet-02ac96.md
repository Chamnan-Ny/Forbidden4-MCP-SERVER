---
id: challenge-angr-cheatsheet-02ac96
name: angr cheatsheet
description: It’s recommended to create a Python virtual environment.
category: pwn
triggers: [angr cheatsheet, general, unknown, angr, cheatsheet]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-a35ed4ae1e48
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# angr cheatsheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-a35ed4ae1e48.json` (`TECH-F78A128EECD32597`)
**Source validation:** `imported`

## When to use

- angr cheatsheet
- general
- Unknown

## Steps

### 1. Installation

It’s recommended to create a Python virtual environment.

```bash
python3 -m venv myenv
source myenv/bin/activate

pip3 install angr
pip3 install monkeyhex
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
