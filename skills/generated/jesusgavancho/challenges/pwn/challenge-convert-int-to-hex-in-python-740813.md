---
id: challenge-convert-int-to-hex-in-python-740813
name: convert int to hex in python
description: We can convert int to hex using hex method in Python. To remove the prefix 0x, exlude the characters from the string with [2:].
category: pwn
triggers: [convert int to hex in python, general, unknown, convert, int, hex, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-e73ff45246b5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert int to hex in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-e73ff45246b5.json` (`TECH-CAF91F50520C1169`)
**Source validation:** `imported`

## When to use

- convert int to hex in python
- general
- Unknown

## Steps

### 1. Conversion

We can convert int to hex using hex method in Python. To remove the prefix 0x, exlude the characters from the string with [2:].

```python
hex(123)
# 0x7b

hex(448378203247)
# 0x68656c6c6f
```

### 2. Conversion (command 2)

We can convert int to hex using hex method in Python. To remove the prefix 0x, exlude the characters from the string with [2:].

```python
hex(123)[2:]
# 7b

hex(448378203247)[2:]
# 68656c6c6f
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
