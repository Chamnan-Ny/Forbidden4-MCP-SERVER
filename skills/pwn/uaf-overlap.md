---
id: gap-pwn-uaf-overlap
name: UAF and heap overlap
description: Inspect allocation/free order and build UAF, double-free, or overlap primitives.
category: pwn
triggers: [uaf, use after free, overlap, double free, heap]
tools: [checksec, strings, objdump, ldd]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-web3-js-cheat-sheet-d72192]
references: [skill:pwn-category-overview, skill:challenge-web3-js-cheat-sheet-d72192]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# UAF / overlap

## Steps

### 1. Map allocation/free/edit operations

```bash
checksec --file="{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'malloc|free|edit|delete|show|uaf|tcache' | head -80
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A10 -E 'malloc@plt|free@plt|read@plt' | head -160
```

### 2. Check libc and chunks

```bash
ldd "{attachment}" 2>/dev/null || true
readelf -sW "{attachment}" 2>/dev/null | grep -E 'malloc|free|system|puts' | head -30
```

## Expected

A dangling pointer, double-free, or overlapping chunk that can target a hook/GOT.
