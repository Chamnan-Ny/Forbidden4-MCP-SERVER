---
id: challenge-zero-padding-in-python-ba94c1
name: zero padding in python
description: For zero-padding to 8-bit, specify 8 as the argument in the zfill method.
category: pwn
triggers: [zero padding in python, general, unknown, zero, padding, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-e94c303ab743
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# zero padding in python

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-e94c303ab743.json` (`TECH-EF258851848CDC25`)
**Source validation:** `imported`

## When to use

- zero padding in python
- general
- Unknown

## Steps

### 1. Zero-padding to 8-bit

For zero-padding to 8-bit, specify 8 as the argument in the zfill method.

```python
'1101'.zfill(8)
# 00001101

'101011'.zfill(8)
# 00101011
```

### 2. Zero-padding to 16-bit

For zero-padding to 16-bit, specify 16 as the argument in the zfill method.

```python
'1101'.zfill(16)
# 0000000000001101

'11100110'.zfill(16)
# 0000000011100110
```

### 3. Zero-padding to 32-bit

For zero-padding to 32-bit, specify 32 as the argument in the zfill method.

```python
'1101'.zfill(32)
# 00000000000000000000000000001101

'11100110'.zfill(32)
# 00000000000000000000000011100110
```

### 4. Zero-padding to 64-bit

For zero-padding to 64-bit, specify 64 as the argument in the zfill method.

```python
'1101'.zfill(64)
# 0000000000000000000000000000000000000000000000000000000000001101

'11100110'.zfill(64)
# 0000000000000000000000000000000000000000000000000000000011100110
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
