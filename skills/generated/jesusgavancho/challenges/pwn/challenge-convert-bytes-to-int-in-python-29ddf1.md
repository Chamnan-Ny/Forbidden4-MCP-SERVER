---
id: challenge-convert-bytes-to-int-in-python-29ddf1
name: convert bytes to int in python
description: For using big endian, we can specify "big" to the byteorder argument (the second argument) of int.from_bytes method in Python.
category: pwn
triggers: [convert bytes to int in python, general, unknown, convert, bytes, int, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-d52e902a0797
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert bytes to int in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-d52e902a0797.json` (`TECH-0FA57A362E3B48CF`)
**Source validation:** `imported`

## When to use

- convert bytes to int in python
- general
- Unknown

## Steps

### 1. Big Endian

For using big endian, we can specify "big" to the byteorder argument (the second argument) of int.from_bytes method in Python.

```python
int.from_bytes(b'hello', byteorder='big')
# 448378203247

int.from_bytes(b'\x00\x01', byteorder='big')
# 1
```

### 2. Little Endian

For using little endian, we can specify "little" to the byteorder argument (the second argument) of int.from_bytes method in Python.

```python
int.from_bytes(b'hello', byteorder='little')
# 478560413032

int.from_bytes(b'\x00\x01', byteorder='little')
# 256
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
