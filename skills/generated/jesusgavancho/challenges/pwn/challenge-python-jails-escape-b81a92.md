---
id: challenge-python-jails-escape-b81a92
name: python jails escape
description: If we faced the Python script as follow, we cannot use common modules used for escalating privileges ("os", "system", etc.). It appeared in Newbie CTF 2019. We need to modify module names to allow us to execute them. This post explains in details.
category: pwn
triggers: [python jails escape, general, unknown, python, jails, escape]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-c44a3e5306a2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# python jails escape

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-c44a3e5306a2.json` (`TECH-06D402D43525781A`)
**Source validation:** `imported`

## When to use

- python jails escape
- general
- Unknown

## Steps

### 1. Payloads (input)

If the "eval" or "exec" modules are accepted, we can input arbitrary code.

```python
eval(input())
# or
exec(input())

> print(open("/etc/passwd", "r").read())
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
