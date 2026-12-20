---
id: challenge-speeds-and-feeds-ab4033
name: Speeds and feeds
description: We have a netcat command given... so how about just connect?
category: reverse
triggers: [speeds and feeds, general, unknown, speeds, feeds]
tools: [netcat, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-6634b03e918f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Speeds and feeds

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-6634b03e918f.json` (`TECH-ACCE291E4DAD7F46`)
**Source validation:** `imported`

## When to use

- Speeds and feeds
- general
- Unknown

## Steps

### 1. Netcat

We have a netcat command given... so how about just connect?

```bash
nc mercury.picoctf.net 16524
G17 G21 G40 G90 G64 P0.003 F50
G0Z0.1
G0Z0.1
G0X0.8276Y3.8621
G1Z0.1
G1X0.8276Y-1.9310
G0Z0.1
G0X1.1034Y3.8621
G1Z0.1
G1X1.1034Y-1.9310
G0Z0.1
G0X1.1034Y3.0345
G1Z0.1
G1X1.6552Y3.5862
G1X2.2069Y3.8621
```

## Placeholders to review

`G17`, `G21`, `G40`, `G90`, `G64`, `F50`, `G0Z0`, `G0X0`, `G1Z0`, `G1X0`, `G0X1`, `G1X1`, `G1X2`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
