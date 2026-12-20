---
id: challenge-convert-string-to-bytes-in-python-c9914d
name: convert string to bytes in python
description: We can use several ways to encode string to bytes in Python. string class has encode method to encode strings to bytes. bytes method converts string to bytes. Also we can specify the format e.g. utf-8, shift_jis as argument.
category: pwn
triggers: [convert string to bytes in python, general, unknown, convert, string, bytes, python]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-c4744b353578
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert string to bytes in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-c4744b353578.json` (`TECH-2A339BE681A14E5A`)
**Source validation:** `imported`

## When to use

- convert string to bytes in python
- general
- Unknown

## Steps

### 1. Conversion

We can use several ways to encode string to bytes in Python. string class has encode method to encode strings to bytes. bytes method converts string to bytes. Also we can specify the format e.g. utf-8, shift_jis as argument.

```python
# Using encode() method
"Hello".encode('utf-8')
"Hello".encode('shift_jis')

# Using bytes() method
bytes("Hello", 'utf-8')
bytes("Hello", 'shift_jis')

# Result: b'Hello'
```

### 2. Decode Bytes to String

By the way, we can decode bytes to string with decode method.

```python
b"Hello".decode()
# Hello
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
