---
id: gap-pwn-heap-tcache
name: Heap and tcache triage
description: Inspect allocator behavior, libc version, and tcache/UAF primitives.
category: pwn
triggers: [heap, tcache, fastbin, uaf, double free, glibc]
tools: [checksec, strings, ldd, readelf, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-metasploit-b4e916]
references: [skill:pwn-category-overview, skill:challenge-metasploit-b4e916]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Heap / tcache

## Steps

### 1. Identify allocator and operations

```bash
checksec --file="{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'malloc|free|tcache|fastbin|uaf|glibc' | head -60
ldd "{attachment}" 2>/dev/null || true
readelf -sW "{attachment}" 2>/dev/null | grep -E 'malloc|free|calloc|realloc|system' | head -40
```

### 2. Inspect menu and edit paths

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B2 -A10 -E 'malloc@plt|free@plt|read@plt' | head -120
```

## Expected

The allocation/free/edit workflow and the libc version needed to choose a
tcache poisoning, UAF, or double-free path.
