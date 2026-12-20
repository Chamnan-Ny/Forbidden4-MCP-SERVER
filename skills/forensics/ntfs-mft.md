---
id: gap-forensics-ntfs-mft
name: NTFS and MFT recovery
description: List NTFS partitions, walk the filesystem, and extract deleted or hidden files.
category: forensics
triggers: [ntfs, mft, disk image, deleted files, sleuthkit]
tools: [mmls, fls, icat, strings]
artifacts: [.dd, .img, .raw, .vhd, .vhdx, .e01]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-bad-memory-forensics-255-solves-50-points-367ab6]
references: [skill:forensics-category-overview, skill:challenge-bad-memory-forensics-255-solves-50-points-367ab6]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# NTFS / MFT

## Steps

### 1. Map partitions and list files

```bash
file "{attachment}"
mmls "{attachment}" 2>/dev/null | head -40
fls -r -p "{attachment}" 2>/dev/null | head -160
```

### 2. Scan and extract interesting files

```bash
fls -r -p "{attachment}" 2>/dev/null | grep -aiE 'flag|secret|user\.txt|root\.txt' | head -40
strings -a "{attachment}" | grep -aE 'flag\{' | head -20
```

## Expected

A deleted or hidden file path and its inode; extract it with `icat image inode`.
