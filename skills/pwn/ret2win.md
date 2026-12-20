---
id: gap-pwn-ret2win
name: ret2win triage
description: Locate win/flag functions, check mitigations, and collect ret gadgets for a ret2win exploit.
category: pwn
triggers: [ret2win, win function, stack overflow, pwn]
tools: [file, checksec, readelf, ROPgadget, objdump, strings]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-buffer-overflow-guide-2-general-steps-5327d0]
references: [skill:pwn-category-overview, skill:challenge-buffer-overflow-guide-2-general-steps-5327d0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ret2win

## Steps

### 1. Find the win path and mitigations

```bash
file "{attachment}"
checksec --file="{attachment}" 2>/dev/null || true
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'win|flag|shell|system' | head -40
objdump -d -M intel "{attachment}" 2>/dev/null | grep -A20 -i '<win' | head -80
```

### 2. Collect a return gadget

```bash
ROPgadget --binary "{attachment}" --only 'ret' 2>/dev/null | head -20
strings -a "{attachment}" | grep -aE 'flag|win|/bin/sh' | head -40
```

## Expected

A win function address, the overflow offset, and a `ret` gadget.
