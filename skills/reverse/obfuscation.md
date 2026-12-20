---
id: gap-reverse-obfuscation
name: Obfuscation and packer triage
description: Detect packers, high entropy, anti-analysis, and unpacking paths.
category: reverse
triggers: [obfuscation, packer, entropy, themida, vmprotect]
tools: [file, strings, binwalk, upx, checksec]
artifacts: [.exe, .dll, .bin]
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# Obfuscation / packer

## Steps

### 1. Detect packing and entropy

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
upx -d -o "{workspace}/unpacked" "{attachment}" 2>&1 | tail -10 || true
checksec --file="{attachment}" 2>/dev/null || true
```

### 2. Find anti-analysis strings

```bash
strings -a "{attachment}" | grep -aiE 'vmprotect|themida|enigma|upx|debugger|virtualbox|qemu' | head -60
```

## Expected

A packer signature, high-entropy section, or unpacked binary.
