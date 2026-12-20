---
id: challenge-or-bitwise-operations-c32cdd
name: or bitwise operations
description: Assume we want to OR operation 0100 and 1001. We can do that using | operator in Python.
category: pwn
triggers: [or bitwise operations, general, unknown, bitwise, operations]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5b1439c370cf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# or bitwise operations

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5b1439c370cf.json` (`TECH-2E29BB5C48C19BAF`)
**Source validation:** `imported`

## When to use

- or bitwise operations
- general
- Unknown

## Steps

### 1. Basic

Assume we want to OR operation 0100 and 1001. We can do that using | operator in Python.

```python
0100
# OR
1001

# Result: 1101
```

### 2. Basic (command 2)

Assume we want to OR operation 0100 and 1001. We can do that using | operator in Python.

```python
0b0100 | 0b1001
# 13 ('1101' in binary)

4 | 9
# 13 ('1101' in binary)

# Binary representation
bin(0b0100 | 0b1001)
# 0b1101
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
