---
id: gap-reverse-firmware
name: Firmware reversing
description: Carve firmware images, identify filesystems, and scan binaries/scripts for flags.
category: reverse
triggers: [firmware, binwalk, squashfs, ubi, router]
tools: [binwalk, file, strings, unsquashfs]
artifacts: [.bin, .img, .fw, .trx]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-ouija-776919]
references: [skill:reverse-category-overview, skill:challenge-ouija-776919]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Firmware

## Steps

### 1. Carve and identify

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>&1 | tail -40
find "{workspace}" -maxdepth 3 -type f -printf '%p %s\n' 2>/dev/null | head -80
```

### 2. Scan extracted content

```bash
grep -RaoE 'flag\{[^}]+\}' "{workspace}" 2>/dev/null | head -40
strings -a "{attachment}" | grep -aE 'flag|password|admin|telnet' | head -80
```

## Expected

A SquashFS/UBI filesystem, embedded scripts, credentials, or the flag.
