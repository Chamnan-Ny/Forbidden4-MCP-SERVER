---
id: challenge-solidity-overflow-and-underflow-188023
name: solidity overflow and underflow
description: Public write-up for solidity overflow and underflow.
category: pwn
triggers: [solidity overflow and underflow, general, unknown, solidity, overflow, underflow]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-7c55e182b342
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# solidity overflow and underflow

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-7c55e182b342.json` (`TECH-A40ADADC39695A53`)
**Source validation:** `imported`

## When to use

- solidity overflow and underflow
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
uint8 value = 255;
value++;
// Result: value = 0
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
uint8 value = 0;
value--;
// Result: value = 255
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
