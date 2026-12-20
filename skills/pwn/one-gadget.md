---
id: gap-pwn-one-gadget
name: One-gadget and patchelf
description: Locate one-gadget constraints, inspect libc, and patch interpreter/rpath.
category: pwn
triggers: [one gadget, one_gadget, patchelf, libc]
tools: [ropper, strings, readelf, patchelf]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-sandbox-evasion-79c69c]
references: [skill:pwn-category-overview, skill:challenge-sandbox-evasion-79c69c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# One-gadget / patchelf

## Steps

### 1. Inspect libc gadgets

```bash
ldd "{attachment}" 2>/dev/null || true
strings -a "$(ldd "{attachment}" 2>/dev/null | awk '/libc/{print $3; exit}')" | grep -aE '/bin/sh' | head -10
ropper --file "$(ldd "{attachment}" 2>/dev/null | awk '/libc/{print $3; exit}')" --search 'execve' 2>/dev/null | head -40
```

### 2. Patch interpreter/rpath if needed

```bash
readelf -lW "{attachment}" 2>/dev/null | grep -i interpreter
patchelf --print-interpreter "{attachment}" 2>/dev/null || true
```

## Expected

A one-gadget address with satisfiable constraints or a corrected loader path.
