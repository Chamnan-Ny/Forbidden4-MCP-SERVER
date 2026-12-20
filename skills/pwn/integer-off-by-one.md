---
id: gap-pwn-integer-off-by-one
name: Integer and off-by-one bugs
description: Inspect size checks, signed/unsigned conversions, and one-byte overwrite paths.
category: pwn
triggers: [integer overflow, off by one, truncation, signed]
tools: [objdump, readelf, strings, checksec]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-buffer-overflow-guide-2-general-steps-5327d0]
references: [skill:pwn-category-overview, skill:challenge-buffer-overflow-guide-2-general-steps-5327d0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Integer / off-by-one

## Steps

### 1. Find size arithmetic

```bash
checksec --file="{attachment}" 2>/dev/null || true
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B3 -A8 -E 'imul|add|sub|movsx|movzx|cmp' | head -160
```

### 2. Inspect read loops

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B5 -A12 -E 'read@plt|recv@plt|fgets|gets' | head -160
```

## Expected

A length check that truncates, overflows, or writes one byte past a buffer.
