---
id: png-chunk-flag-extraction
name: PNG chunk flag extraction
description: Promoted from a solved attempt.
category: stego
triggers: [png, chunk, flag, extraction]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 60
network: false
validation: tested
source_type: promoted_attempt
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---

# PNG chunk flag extraction

> Promoted from attempt `hacklido-png`. Commands tested successfully.

## Evidence

PREFIX{redacted_flag}

## Commands

```bash
grep -a -h -oE 'HackCTF\{[^}]+\}' /mnt/hgfs/CTF/Hacklido/challenge.png
```
