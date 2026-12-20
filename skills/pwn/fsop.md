---
id: gap-pwn-fsop
name: FILE structure exploitation
description: Inspect libc FILE/IO structures and identify FSOP or house-of-apple paths.
category: pwn
triggers: [fsop, file structure, _IO_, house of apple, vtable]
tools: [readelf, strings, objdump, ROPgadget]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-sqlmap-fc162f]
references: [skill:pwn-category-overview, skill:challenge-sqlmap-fc162f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# FSOP

## Steps

### 1. Identify libc and FILE operations

```bash
ldd "{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aE '_IO_|fopen|fwrite|fclose|setvbuf' | head -60
readelf -sW "{attachment}" 2>/dev/null | grep -E '_IO_|fopen|fwrite|fclose|exit' | head -40
```

### 2. Find writes and exit paths

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B3 -A8 -E 'fwrite|fclose|exit@plt' | head -120
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -30
```

## Expected

A controllable FILE pointer and an exit/fclose path to a vtable gadget.
