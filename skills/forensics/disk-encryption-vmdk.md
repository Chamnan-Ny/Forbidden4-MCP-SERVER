---
id: gap-forensics-disk-encryption-vmdk
name: Disk encryption and VMDK
description: Inspect BitLocker/LUKS/VMDK images and recover keys or mountable volumes.
category: forensics
triggers: [bitlocker, luks, vmdk, encrypted disk, vshadow]
tools: [file, qemu-img, bitlocker2john, cryptsetup]
artifacts: [.vmdk, .vhd, .vhdx, .img, .dd]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-disk-disk-sleuth-aae51f]
references: [skill:forensics-category-overview, skill:challenge-disk-disk-sleuth-aae51f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Disk encryption / VMDK

## Steps

### 1. Identify the container

```bash
file "{attachment}"
qemu-img info "{attachment}" 2>/dev/null | head -40
```

### 2. Extract BitLocker/LUKS material

```bash
bitlocker2john -i "{attachment}" 2>/dev/null | head -40
cryptsetup luksDump "{attachment}" 2>/dev/null | head -40
strings -a "{attachment}" | grep -aE 'flag|recovery|password' | head -40
```

## Expected

A recovery key/hash, LUKS header, mountable volume, or the flag.
