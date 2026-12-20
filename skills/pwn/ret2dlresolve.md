---
id: gap-pwn-ret2dlresolve
name: ret2dlresolve
description: Build a fake relocation and resolve system without a libc leak.
category: pwn
triggers: [ret2dlresolve, dlresolve, relocation, no leak]
tools: [readelf, ROPgadget, objdump, python3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-sandbox-evasion-79c69c]
references: [skill:pwn-category-overview, skill:challenge-sandbox-evasion-79c69c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ret2dlresolve

## Steps

### 1. Inspect dynamic symbols/sections

```bash
readelf -dW "{attachment}" 2>/dev/null | head -40
readelf -sW "{attachment}" 2>/dev/null | grep -E 'system|read|write|plt'
readelf -SW "{attachment}" 2>/dev/null | grep -E 'dynstr|dynsym|rela'
```

### 2. Find the call/PLT stub and stack pivot

```bash
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -40
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A10 -E 'read@plt|write@plt' | head -80
```

## Expected

Writable `.bss`, a `read` call, and a PLT stub for the fake relocation.
