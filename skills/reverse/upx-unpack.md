---
id: gap-reverse-upx-unpack
name: UPX unpack and inspect
description: Detect and unpack UPX, then re-run strings and static checks on the unpacked binary.
category: reverse
triggers: [upx, packed, unpack, packer]
tools: [upx, file, checksec, strings]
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
# UPX unpack

## Steps

### 1. Detect and unpack

```bash
file "{attachment}"
upx -d -o "{workspace}/unpacked" "{attachment}" 2>&1 | tail -20 || true
file "{workspace}/unpacked" 2>/dev/null || true
```

### 2. Inspect the unpacked binary

```bash
checksec --file="{workspace}/unpacked" 2>/dev/null || true
strings -a "{workspace}/unpacked" 2>/dev/null | grep -aE 'flag|correct|wrong|password' | head -60
```

## Expected

The packed binary becomes a normal ELF/PE with readable strings and symbols.
