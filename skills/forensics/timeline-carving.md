---
id: gap-forensics-timeline-carving
name: Timeline and carving
description: Build a filesystem timeline and carve embedded files from disk/memory images.
category: forensics
triggers: [timeline, carving, foremost, mactime, deleted]
tools: [fls, mactime, foremost, binwalk, strings]
artifacts: [.dd, .img, .raw, .mem]
requires: [attachment]
auto: true
trusted: true
priority: 83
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
# Timeline / carving

## Steps

### 1. Build a timeline

```bash
fls -r -m / "{attachment}" 2>/dev/null > "{workspace}/bodyfile.txt"
mactime -b "{workspace}/bodyfile.txt" -d 2>/dev/null | head -120
```

### 2. Carve embedded files

```bash
foremost -T -i "{attachment}" -o "{workspace}/carved" 2>/dev/null || true
find "{workspace}/carved" -type f -printf '%p %s\n' 2>/dev/null | head -60
```

## Expected

A suspicious file timestamp, deleted artifact, or carved flag file.
