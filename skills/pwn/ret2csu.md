---
id: gap-pwn-ret2csu
name: ret2csu
description: Use __libc_csu_init gadgets to control rdi/rsi/rdx and call functions without libc leaks.
category: pwn
triggers: [ret2csu, csu, __libc_csu_init, gadget]
tools: [ROPgadget, objdump, readelf]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# ret2csu

## Steps

### 1. Find CSU gadgets

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -A40 '<__libc_csu_init>' | head -100
ROPgadget --binary "{attachment}" --only 'pop|ret|mov|call' 2>/dev/null | head -60
readelf -sW "{attachment}" 2>/dev/null | grep -E 'csu|init|plt'
```

## Expected

The two CSU gadgets that set `rdi/rsi/rdx` and call a function pointer.
