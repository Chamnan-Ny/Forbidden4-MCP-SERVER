---
id: challenge-convert-int-to-binary-in-python-4e47e6
name: convert int to binary in python
description: We can specify 8-bit by prepending {0:08b} before the format method. Alternatively, zfill method can be used for this purpose.
category: pwn
triggers: [convert int to binary in python, general, unknown, convert, int, binary, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-bebf8ca2afa7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert int to binary in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-bebf8ca2afa7.json` (`TECH-86D783FCCC667202`)
**Source validation:** `imported`

## When to use

- convert int to binary in python
- general
- Unknown

## Steps

### 1. Int -> N-bit

Specify 'b' in the format method in Python.

```python
format(123, 'b')

# 1111011
```

### 2. Int -> 8-bit

We can specify 8-bit by prepending {0:08b} before the format method. Alternatively, zfill method can be used for this purpose.

```python
'{0:08b}'.format(123, 'b')
format(123, 'b').zfill(8)

# 01111011
```

### 3. Int -> 16-bit

This is also the same as above, we can specify 16-bit by prepending {0:016b}, or zfill method can be used.

```python
'{0:016b}'.format(123, 'b')
format(123, 'b').zfill(16)

# 0000000001111011
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
