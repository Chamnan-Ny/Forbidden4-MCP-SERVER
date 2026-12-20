---
id: challenge-index-00475a
name: index
description: To check if a binary is compressed with packer such as UPX, dump the hex and extract text related to the packer as below. If found, we can decompress it.
category: pwn
triggers: [index, buffer_overflow, unknown]
tools: [gdb, checksec, objdump, strings, file, ltrace, strace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-db802abd8238
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-db802abd8238.json` (`TECH-FD6F099D2C696036`)
**Source validation:** `imported`

## When to use

- index
- buffer_overflow
- Unknown

## Steps

### 1. Packer Detection

To check if a binary is compressed with packer such as UPX, dump the hex and extract text related to the packer as below. If found, we can decompress it.

```bash
# -B: Print before 20 lines from matched string.
# -A: Print after 20 lines from matched string.
hd ./sample | grep UPX -B 20 -A 20

xxd ./sample | grep UPX -B 20 -A 20
```

### 2. Packer Detection (command 2)

To check if a binary is compressed with packer such as UPX, dump the hex and extract text related to the packer as below. If found, we can decompress it.

```bash
upx -d ./sample
```

## Placeholders to review

`UPX`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
