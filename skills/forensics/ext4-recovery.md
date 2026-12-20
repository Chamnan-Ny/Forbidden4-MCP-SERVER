---
id: gap-forensics-ext4-recovery
name: Ext4 filesystem recovery
description: List ext4 files, recover deleted inodes, and scan the journal.
category: forensics
triggers: [ext4, debugfs, disk image, deleted files, journal]
tools: [debugfs, fls, icat, strings]
artifacts: [.dd, .img, .raw, .ext4]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-wimble-forensics-808-solves-50-points-2bec9d]
references: [skill:forensics-category-overview, skill:challenge-wimble-forensics-808-solves-50-points-2bec9d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Ext4 recovery

## Steps

### 1. List the filesystem

```bash
file "{attachment}"
debugfs -R 'ls -l /' "{attachment}" 2>/dev/null | head -100
fls -r -p "{attachment}" 2>/dev/null | head -160
```

### 2. Recover interesting files

```bash
fls -r -p "{attachment}" 2>/dev/null | grep -aiE 'flag|secret|deleted|\.txt' | head -40
debugfs -R 'cat /flag' "{attachment}" 2>/dev/null | head -40
strings -a "{attachment}" | grep -aE 'flag\{' | head -20
```

## Expected

A deleted/hidden file, journal entry, or the flag.
