---
id: gap-pwn-format-string
name: Format-string triage
description: Find printf-family calls and format-string offsets for arbitrary read/write.
category: pwn
triggers: [format string, printf, fmtstr, %p, %n]
tools: [checksec, objdump, strings, readelf]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 86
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
# Format string

## Steps

### 1. Find the vulnerable call

```bash
checksec --file="{attachment}" 2>/dev/null || true
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B3 -A8 -E 'printf|scanf|fprintf|snprintf' | head -120
strings -a "{attachment}" | grep -aE '%p|%s|%n|%x|flag' | head -40
```

### 2. Locate argument offsets

```bash
readelf -sW "{attachment}" 2>/dev/null | grep -E 'printf|scanf|read|gets' | head -30
```

## Expected

A user-controlled format string and a stack offset that leaks or writes memory.
