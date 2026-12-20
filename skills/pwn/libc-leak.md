---
id: gap-pwn-libc-leak
name: libc leak and ret2libc
description: Leak a libc address through PLT/GOT or format string, then build ret2libc.
category: pwn
triggers: [libc leak, ret2libc, got, plt, leak]
tools: [checksec, readelf, objdump, ROPgadget, ldd]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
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
# libc leak / ret2libc

## Steps

### 1. Identify leak and calls

```bash
checksec --file="{attachment}" 2>/dev/null || true
readelf -sW "{attachment}" 2>/dev/null | grep -E 'puts|printf|write|read|system'
objdump -d -M intel -j .plt "{attachment}" 2>/dev/null | head -80
ldd "{attachment}" 2>/dev/null || true
```

### 2. Build the second-stage ROP

```bash
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | grep -E 'pop rdi|ret' | head -20
```

## Expected

A leaked libc address via `puts@plt(puts@got)`, then `system("/bin/sh")`.
