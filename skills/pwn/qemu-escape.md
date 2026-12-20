---
id: gap-pwn-qemu-escape
name: QEMU/hypervisor escape
description: Triage QEMU devices and identify MMIO/DMA escape surfaces.
category: pwn
triggers: [qemu, hypervisor, mmio, dma, escape]
tools: [file, strings, readelf, binwalk]
artifacts: [.bin, .qcow2, .elf]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-sqlmap-fc162f]
references: [skill:pwn-category-overview, skill:challenge-sqlmap-fc162f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# QEMU escape

## Steps

### 1. Identify the device and version

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'QEMU|PCI|MMIO|DMA|flag|virtio' | head -80
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'mmio|dma|virtio|flag' | head -40
```

## Expected

A device model, MMIO/DMA handler, or the flag path.
