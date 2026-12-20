---
id: challenge-reversing-ole-7d4164
name: reversing ole
description: It dumps the information of the OLE files. Then decrypt the output using online tools like CyberChef.
category: pwn
triggers: [reversing ole, mitigations, unknown, reversing, ole]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-d600408f5b7c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# reversing ole

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-d600408f5b7c.json` (`TECH-6CFEBA1C1938EDCE`)
**Source validation:** `imported`

## When to use

- reversing ole
- mitigations
- Unknown

## Steps

### 1. Oledump

It dumps the information of the OLE files. Then decrypt the output using online tools like CyberChef.

```bash
oledump.py example.doc

# -s: stream number to analyze
# -d: dump
oledump.py -s 8 -d example.doc
oledump.py -s 9 -d example.doc
```

**Expected:** output using online tools like CyberChef.

### 2. Olevba

Download the Oletools to use it. Copy the above Visual Basic code, and access to OneCompiler. Select the programming language "Visual Basic". Paste the copied code to the editor, then click Run.

```bash
olevba example.docm
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
