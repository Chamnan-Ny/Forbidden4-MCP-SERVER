---
id: gap-pwn-canary-pie
name: Canary and PIE bypass
description: Find canary/PIE leaks and build a partial-overwrite or leak-first chain.
category: pwn
triggers: [canary, pie, aslr, partial overwrite, leak]
tools: [checksec, readelf, objdump, ROPgadget]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-t3-escaping-the-blizzard-97cdea]
references: [skill:pwn-category-overview, skill:challenge-t3-escaping-the-blizzard-97cdea]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Canary / PIE

## Steps

### 1. Identify mitigations and leak paths

```bash
checksec --file="{attachment}" 2>/dev/null || true
readelf -hW "{attachment}" 2>/dev/null | grep -E 'Type|Entry'
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A10 -E 'printf|puts|write|read' | head -160
```

### 2. Find partial overwrite gadgets

```bash
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -40
```

## Expected

A canary leak, PIE base leak, or a one/two-byte partial overwrite target.
