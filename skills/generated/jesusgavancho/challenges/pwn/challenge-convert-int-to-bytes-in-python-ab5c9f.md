---
id: challenge-convert-int-to-bytes-in-python-ab5c9f
name: convert int to bytes in python
description: Using the to_bytes built-in method in Python, we can conavert int to bytes. In addition, we can specify the length to the first argument in to_bytes method.
category: pwn
triggers: [convert int to bytes in python, general, unknown, convert, int, bytes, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-10af1add36a0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert int to bytes in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-10af1add36a0.json` (`TECH-4DF0ADFA96FE132C`)
**Source validation:** `imported`

## When to use

- convert int to bytes in python
- general
- Unknown

## Steps

### 1. Big Endian

By specifying 'big' to the byteorder argument, the result is the big endian bytes order.

```python
num = 1234

num.to_bytes(2, byteorder='big')
# b'\x04\xd2'

num.to_bytes(3, byteforder='big')
# b'\x00\x04\xd2'

num.to_bytes(4, byteorder='big')
# b'\x00\x00\x04\xd2'
```

**Expected:** the result is the big endian bytes order.

### 2. Little Endian

By specifying 'big' to the byteorder argument, the result is the little endian bytes order.

```python
num = 1234

num.to_bytes(2, byteorder='little')
# b'\xd2\x04

num.to_bytes(3, byteorder='little')
# b'\xd2\x04\x00'

num.to_bytes(4, byteorder='little')
# b'\xd2\x04\x00\x00'
```

**Expected:** the result is the little endian bytes order.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
