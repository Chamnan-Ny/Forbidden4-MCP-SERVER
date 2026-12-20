---
id: pwn-category-overview
name: PWN category workflow
description: Category-level PWN workflow: binary recon, mitigations, debugging, exploitation, and remote service validation.
category: pwn
version: 1.0.0
level: category
triggers: [pwn, binary exploitation, buffer overflow, rop, heap, format string]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# PWN category workflow

## Workflow

1. Identify architecture, mitigations, symbols, and imported functions with `file`, `checksec`, `nm`, `strings`, and disassembly.
2. Confirm the primitive locally in GDB/pwndbg, then reproduce against the authorized remote service.
3. Build the minimal exploit chain (ret2win/ret2libc/ROP/heap/format string), leak required addresses, and verify the recovered flag.
