---
id: challenge-transformation-db0041
name: Transformation
description: You could simply use [cyberchef]() on the magic setting, and get the flag <REDACTED_FLAG>. Or use this:
category: reverse
triggers: [transformation, general, unknown]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-6032a7ecabe1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Transformation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-6032a7ecabe1.json` (`TECH-79FF9D1312422480`)
**Source validation:** `imported`

## When to use

- Transformation
- general
- Unknown

## Steps

### 1. Solution

You could simply use [cyberchef]() on the magic setting, and get the flag <REDACTED_FLAG>. Or use this:

```python
decode = '灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸彥ㄴㅡて㝽'
print(decode.encode('utf-16-be'))
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
