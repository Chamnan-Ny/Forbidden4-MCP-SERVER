---
id: gap-reverse-uefi
name: UEFI firmware reversing
description: Carve UEFI volumes/modules and inspect SMM/PEIM code and strings.
category: reverse
triggers: [uefi, smm, peim, firmware, bios]
tools: [binwalk, strings, file]
artifacts: [.bin, .rom, .fd, .cap]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-zerion-malware-1315-solves-50-points-a69241]
references: [skill:reverse-category-overview, skill:challenge-zerion-malware-1315-solves-50-points-a69241]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# UEFI

## Steps

### 1. Carve volumes

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f -maxdepth 4 -printf '%p %s\n' 2>/dev/null | head -80
```

### 2. Scan module strings

```bash
strings -a "{attachment}" | grep -aiE 'flag|SMM|PEIM|DXE|Setup|password' | head -120
```

## Expected

A UEFI module, SMM handler, setup variable, or the flag.
