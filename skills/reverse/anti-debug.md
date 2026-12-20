---
id: gap-reverse-anti-debug
name: Anti-debug and anti-VM bypass
description: Identify ptrace/timing/VM checks and bypass them with GDB or patching.
category: reverse
triggers: [anti-debug, ptrace, anti-vm, timing]
tools: [gdb, strings, objdump, strace]
artifacts: []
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
# Anti-debug / anti-VM

## Steps

### 1. Find checks

```bash
strings -a "{attachment}" | grep -aiE 'ptrace|debug|vmware|virtualbox|qemu|TracerPid|LD_PRELOAD' | head -60
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A8 -E 'ptrace|TracerPid|rdtsc' | head -120
```

### 2. Bypass under GDB

```bash
gdb -q -batch -ex 'file "{attachment}"' -ex 'set follow-fork-mode parent' \
  -ex 'catch syscall ptrace' -ex 'run' 2>&1 | tail -80
```

## Expected

The anti-debug branch and a patch/NOP or GDB setting that bypasses it.
