---
id: gap-reverse-riscv-mips
name: RISC-V and MIPS reversing
description: Identify RISC-V/MIPS binaries and run them under QEMU user emulation.
category: reverse
triggers: [risc-v, mips, qemu, cross architecture]
tools: [file, readelf, qemu-riscv64, qemu-mips, strings]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-pre-4e0130]
references: [skill:reverse-category-overview, skill:challenge-pre-4e0130]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RISC-V / MIPS

## Steps

### 1. Identify and run

```bash
file "{attachment}"
readelf -hW "{attachment}" 2>/dev/null | head -20
qemu-riscv64 "{attachment}" 2>&1 | head -20 || qemu-mips "{attachment}" 2>&1 | head -20 || true
```

### 2. Scan strings and symbols

```bash
strings -a "{attachment}" | grep -aE 'flag|correct|wrong' | head -60
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'main|flag|win' | head -30
```

## Expected

Architecture, validation function, or the flag.
