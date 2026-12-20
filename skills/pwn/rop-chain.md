---
id: gap-pwn-rop-chain
name: ROP chain builder
description: Collect pop/ret gadgets and PLT/symbol addresses for a ret2libc or ROP chain.
category: pwn
triggers: [rop, ret2libc, gadget, pop rdi, plt]
tools: [checksec, ROPgadget, ropper, readelf, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-abusing-windows-internals-eeff73]
references: [skill:pwn-category-overview, skill:challenge-abusing-windows-internals-eeff73]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ROP chain

## Steps

### 1. Collect gadgets and symbols

```bash
checksec --file="{attachment}" 2>/dev/null || true
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -60
ropper --file "{attachment}" --search 'pop rdi; ret' 2>/dev/null | head -20
readelf -sW "{attachment}" 2>/dev/null | grep -E 'system|execve|puts|read|write' | head -30
```

### 2. Inspect PLT and sections

```bash
objdump -d -M intel -j .plt "{attachment}" 2>/dev/null | head -80
readelf -lW "{attachment}" 2>/dev/null | grep -E 'GNU_STACK|GNU_RELRO|LOAD'
```

## Expected

`pop rdi; ret`, `ret`, `system@plt`, and the writable/GOT addresses needed for
the chain.
