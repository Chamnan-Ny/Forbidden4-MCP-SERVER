---
id: challenge-windbg-cheatsheet-012e44
name: windbg cheatsheet
description: If got the error when loading symbols, try the following to verbose output:
category: pwn
triggers: [windbg cheatsheet, general, unknown, windbg, cheatsheet]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-71012ed34867
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# windbg cheatsheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-71012ed34867.json` (`TECH-2731BF500513250C`)
**Source validation:** `imported`

## When to use

- windbg cheatsheet
- general
- Unknown

## Steps

### 1. Help

See command usage by opening the help menu.

```bash
.hh

.hh 
# e.g.
.hh .reload
```

### 2. Troubleshoot for Loading Symbols

If got the error when loading symbols, try the following to verbose output:

```bash
# Verbose listing of everything the symbol handler tries.
!sym noisy
.reload /f
```

### 3. Exception Analysis

If the application crashed when debugging, use the following command to analyze it.

```bash
!analyze -v
```

### 4. dt (Display Type)

Display fields and values.

```bash
# TEB (Thread Environment Block)
dt _teb
# -v: Verbose output
dt -v _teb

# PEB (Process Environment Block)
dt _peb
# @$peb: Refer to the PEB of the current process.
dt _peb @$peb

# LDR
dt _PEB_LDR_DATA
# poi: Dereference
dt _PEB_LDR_DATA poi(@$peb+0x123)
dt _LDR_DATA_TABLE_ENTRY
dt _LDR_DATA_TABLE_ENTRY 0x123

dt nt!_LIST_ENTRY
```

## Placeholders to review

`TEB`, `PEB`, `LDR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
