---
id: challenge-convert-character-to-unicode-in-python-cc2cc7
name: convert character to unicode in python
description: Using chr method in Python, we can convert Unicode to a character as below. By the way, use ord method to convert character to a Unicode.
category: pwn
triggers: [convert character to unicode in python, general, unknown, convert, character, unicode, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-1ffaf3cd4fd0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert character to unicode in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-1ffaf3cd4fd0.json` (`TECH-FF09022E1F39D1E9`)
**Source validation:** `imported`

## When to use

- convert character to unicode in python
- general
- Unknown

## Steps

### 1. Conversion

We can use ord method in Python to convert a character to Unicode. By the way, use chr method to convert Unicode to a character.

```python
ord('a')
# 97
```

### 2. Conversion (command 2)

We can use ord method in Python to convert a character to Unicode. By the way, use chr method to convert Unicode to a character.

```python
chr(97)
# a
```

### 3. Conversion

Using chr method in Python, we can convert Unicode to a character as below. By the way, use ord method to convert character to a Unicode.

```python
chr(97)
# a

chr(98)
# b
```

### 4. Conversion (command 2)

Using chr method in Python, we can convert Unicode to a character as below. By the way, use ord method to convert character to a Unicode.

```python
ord('a')
# 97
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
