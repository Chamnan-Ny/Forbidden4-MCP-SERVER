---
id: challenge-convert-character-to-binary-in-python-cef2dd
name: convert character to binary in python
description: Using format method, the given character is converted to bits.
category: pwn
triggers: [convert character to binary in python, general, unknown, convert, character, binary, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-cddee70390b3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert character to binary in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-cddee70390b3.json` (`TECH-2D278C6054A49357`)
**Source validation:** `imported`

## When to use

- convert character to binary in python
- general
- Unknown

## Steps

### 1. Character -> N-bit

Using format method, the given character is converted to bits.

```python
char = 'a'
format(ord(char), 'b')
# 1100001
```

### 2. Character -> 8-bit

We can specify 8-bit representation by prepending {0:08b} before the format method.

```python
char = 'a'
'{0:08b}'.format(ord(char), 'b')
# 01100001
```

### 3. Character -> 16-bit

We can specify 16-bit representation by prepending {0:016b} before the format method.

```python
char = 'a'
'{0:016b}'.format(ord(char), 'b')
# 0000000001100001
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
