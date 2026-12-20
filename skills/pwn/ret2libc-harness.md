---
id: gap-pwn-ret2libc-harness
name: Automated ret2libc/ROP harness
description: Generate a pwntools exploit skeleton from a binary and libc.
category: pwn
triggers: [ret2libc, pwntools, rop, exploit harness]
tools: [python3, pwn, checksec, ROPgadget]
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
# ret2libc harness

## Steps

### 1. Inspect the binary

```bash
checksec --file="{attachment}" 2>/dev/null || true
ldd "{attachment}" 2>/dev/null || true
ROPgadget --binary "{attachment}" --only 'pop|ret' 2>/dev/null | head -30
```

### 2. Generate the skeleton

```python
from pwn import *
context.binary = elf = ELF(r"{attachment}", checksec=False)
libc = ELF("libc.so.6", checksec=False)
rop = ROP(elf)
print("arch", context.arch, "pie", elf.pie, "canary", elf.canary)
print("pop rdi", hex(rop.find_gadget(["pop rdi", "ret"]).address) if rop.find_gadget(["pop rdi", "ret"]) else "none")
print("ret", hex(rop.find_gadget(["ret"]).address) if rop.find_gadget(["ret"]) else "none")
print("puts", hex(elf.plt.get("puts", 0)), "got", hex(elf.got.get("puts", 0)))
# Build leak: puts@plt(puts@got), then ret2main, then system("/bin/sh").
```

## Expected

A complete ret2libc skeleton with leak and second-stage chain.
