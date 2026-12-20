---
id: gap-forensics-vss-usb
name: VSS and USB artifacts
description: Inspect Volume Shadow Copies and USBSTOR/registry artifacts.
category: forensics
triggers: [vss, shadow copy, usbstor, usb, windows]
tools: [fls, mmls, strings, grep]
artifacts: [.dd, .img, .raw, .vhd]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-windows-forensics-2-298cb0]
references: [skill:forensics-category-overview, skill:challenge-windows-forensics-2-298cb0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# VSS / USB

## Steps

### 1. Find shadow copies and USB artifacts

```bash
mmls "{attachment}" 2>/dev/null | head -30
fls -r -p "{attachment}" 2>/dev/null | grep -aiE 'System Volume Information|USBSTOR|setupapi|\.vhdx' | head -60
```

### 2. Scan strings

```bash
strings -a "{attachment}" | grep -aiE 'USBSTOR|Ven_|Prod_|flag\{|shadow' | head -120
```

## Expected

A shadow-copy path, USB device serial, or the flag.
