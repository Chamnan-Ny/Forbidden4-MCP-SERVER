---
id: gap-reverse-shellcode-analysis
name: Shellcode analysis
description: Disassemble raw shellcode and identify syscalls, strings, and decoder stubs.
category: reverse
triggers: [shellcode, raw, ndisasm, decoder]
tools: [ndisasm, objdump, strings]
artifacts: [.bin, .raw, .sc]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Shellcode analysis

## Steps

### 1. Disassemble raw bytes

```bash
ndisasm -b 64 "{attachment}" 2>/dev/null | head -120
objdump -D -b binary -m i386:x86-64 -M intel "{attachment}" 2>/dev/null | head -120
```

### 2. Extract strings and syscalls

```bash
strings -a "{attachment}" | grep -aE 'flag|/bin/sh|http|execve' | head -40
```

## Expected

Syscall numbers, decoder loop, embedded strings, or the flag.
