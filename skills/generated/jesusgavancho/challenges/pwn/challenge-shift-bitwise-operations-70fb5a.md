---
id: challenge-shift-bitwise-operations-70fb5a
name: shift bitwise operations
description: Assume we want to left bit shift the binary 0100 as below. We can achieve this using the << operator in Python.
category: pwn
triggers: [shift bitwise operations, general, unknown, shift, bitwise, operations]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-3d5f33ccced4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# shift bitwise operations

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-3d5f33ccced4.json` (`TECH-35DCB8A10807F1DB`)
**Source validation:** `imported`

## When to use

- shift bitwise operations
- general
- Unknown

## Steps

### 1. Left Bit Shift

Assume we want to left bit shift the binary 0100 as below. We can achieve this using the << operator in Python.

```python
0b100 << 1
# 8 ('1000' in binary)

4 << 1
# 8 ('1000' in binary)

# Output as the binary representation
bin(8 << 1)
# 0b1000
```

**Expected:** 0100 -> 1000

### 2. Right Bit Shift

Assume we want to right bit shift the binary 0100 as below. We can achieve this using the >> operator in Python.

```python
0b100 >> 1
# 2 ('10' in binary)

4 >> 1
# 2 ('10' in binary)

bin(4 >> 1)
# 0b10
```

**Expected:** 0100 -> 0010

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
