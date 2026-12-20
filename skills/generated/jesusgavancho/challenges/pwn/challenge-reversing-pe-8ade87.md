---
id: challenge-reversing-pe-8ade87
name: reversing pe
description: There are many tools to analyze PE headers, such as wxHexEditor, pe-tree. pe-tree is a tool that views PE files in a tree-view. It will take about a few minutes to open.
category: pwn
triggers: [reversing pe, mitigations, unknown, reversing]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-0038a8ee0358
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
# reversing pe

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-0038a8ee0358.json` (`TECH-B941A2988C150864`)
**Source validation:** `imported`

## When to use

- reversing pe
- mitigations
- Unknown

## Steps

### 1. PE Headers

There are many tools to analyze PE headers, such as wxHexEditor, pe-tree. pe-tree is a tool that views PE files in a tree-view. It will take about a few minutes to open.

```bash
pe-tree ./executable
```

### 2. Identify Packers of Packed Executable

pecheck is a command-line tool which analyze PE files. When results appears, check the section name in the PE Section.

```bash
pecheck ./executable
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
