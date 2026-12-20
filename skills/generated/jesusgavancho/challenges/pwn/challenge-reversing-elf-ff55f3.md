---
id: challenge-reversing-elf-ff55f3
name: reversing elf
description: Public write-up for reversing elf.
category: pwn
triggers: [reversing elf, general, unknown, reversing, elf]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5ea60df286f9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# reversing elf

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5ea60df286f9.json` (`TECH-3F3196CD6512B895`)
**Source validation:** `imported`

## When to use

- reversing elf
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
# -a: All
readelf ./sample -a
# -p: Dump the contents of section
readelf ./sample -p .data
readelf ./sample -p .text
readelf ./sample -p .interp

# Change MSB  LSB by editing binary number.
hexedit ./sample
(MSB) 7F 45 4C 46  02 02 01 ...  (LSB) 7F 45 4C 46  02 01 01 ...

# Display shared object dependencies
ldd ./sample
```

## Placeholders to review

`MSB`, `LSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
