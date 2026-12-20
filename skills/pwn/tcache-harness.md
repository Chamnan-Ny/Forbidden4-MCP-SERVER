---
id: gap-pwn-tcache-harness
name: Automated tcache/UAF harness
description: Generate a pwntools skeleton for tcache poisoning/UAF against a libc.
category: pwn
triggers: [tcache harness, uaf harness, pwntools, heap exploit]
tools: [python3, pwn, checksec, ldd]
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
# tcache harness

## Steps

### 1. Identify libc and hooks

```bash
ldd "{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'malloc|free|tcache|edit|show' | head -40
```

### 2. Generate the heap skeleton

```python
from pwn import *
context.binary = elf = ELF(r"{attachment}", checksec=False)
libc = ELF("libc.so.6", checksec=False)
print("libc", libc.path, "free_hook", hex(libc.sym.get("__free_hook", 0)))
print("system", hex(libc.sym.get("system", 0)))
print("binsh", hex(next(libc.search(b"/bin/sh"))))
# Implement: alloc A, free A, edit A -> poisoned fd, alloc twice, overwrite hook.
```

## Expected

A heap exploit skeleton targeting tcache fd or a hook.
