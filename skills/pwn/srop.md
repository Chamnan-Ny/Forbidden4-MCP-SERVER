---
id: gap-pwn-srop
name: SROP and syscall gadgets
description: Find syscall/rt_sigreturn gadgets and build a sigreturn-oriented chain.
category: pwn
triggers: [srop, sigreturn, syscall, rax]
tools: [ROPgadget, ropper, readelf, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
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
# SROP

## Steps

### 1. Find syscall and sigreturn setup

```bash
ROPgadget --binary "{attachment}" --only 'syscall|pop|ret' 2>/dev/null | head -80
ropper --file "{attachment}" --search 'syscall; ret' 2>/dev/null | head -20
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A8 'syscall' | head -100
```

### 2. Check for `rax` control

```bash
readelf -sW "{attachment}" 2>/dev/null | grep -E 'read|write|mprotect|execve'
```

## Expected

A `syscall; ret` gadget and a way to set `rax=15` for `rt_sigreturn`.
