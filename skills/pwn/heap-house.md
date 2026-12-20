---
id: gap-pwn-heap-house
name: Heap house techniques
description: Select a house-of-* technique from the available glibc primitive and version.
category: pwn
triggers: [house of force, house of lore, house of einherjar, house of spirit]
tools: [readelf, strings, ldd, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 81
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
# Heap houses

## Steps

### 1. Identify glibc and primitive

```bash
ldd "{attachment}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'glibc|malloc|free|tcache|house' | head -60
readelf -sW "{attachment}" 2>/dev/null | grep -E 'malloc|free|system|__free_hook|__malloc_hook' | head -30
```

### 2. Inspect the allocation flow

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A12 -E 'malloc@plt|free@plt' | head -180
```

## Expected

A top-chunk overwrite, unsorted-bin attack, or hook target matching the libc.
