---
id: gap-reverse-gdb-dynamic
name: GDB dynamic tracing
description: Run the binary under GDB, list functions, disassemble main, and inspect runtime strings/registers.
category: reverse
triggers: [gdb, dynamic analysis, debugger, runtime]
tools: [gdb, file, strings]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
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
# GDB dynamic tracing

## Steps

### 1. List functions and disassemble entry points

```bash
file "{attachment}"
gdb -q -batch -ex 'file "{attachment}"' -ex 'info functions' \
  -ex 'disassemble main' -ex 'disassemble _start' 2>&1 | tail -160
```

### 2. Run and inspect strings/registers

```bash
gdb -q -batch -ex 'file "{attachment}"' -ex 'run' \
  -ex 'info registers' -ex 'x/32gx $rsp' 2>&1 | tail -120
strings -a "{attachment}" | grep -aE 'flag|correct|wrong|password' | head -40
```

## Expected

The comparison function, runtime arguments, or a flag/decoded string.
