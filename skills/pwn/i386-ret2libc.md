---
id: gap-pwn-i386-ret2libc
name: i386 ret2libc
description: Build a 32-bit ret2libc chain with stack arguments.
category: pwn
triggers: [i386, 32 bit, ret2libc, x86]
tools: [file, checksec, readelf, ROPgadget, ldd]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-t3-escaping-the-blizzard-97cdea]
references: [skill:pwn-category-overview, skill:challenge-t3-escaping-the-blizzard-97cdea]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# i386 ret2libc

## Steps

### 1. Identify 32-bit layout

```bash
file "{attachment}"
checksec --file="{attachment}" 2>/dev/null || true
readelf -hW "{attachment}" 2>/dev/null | grep -E 'Class|Machine'
ldd "{attachment}" 2>/dev/null || true
```

### 2. Find system/puts and gadgets

```bash
readelf -sW "{attachment}" 2>/dev/null | grep -E 'system|puts|read|write'
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -40
```

## Expected

`system@plt`, a `ret` alignment gadget, and the 32-bit calling convention.
