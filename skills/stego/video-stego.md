---
id: gap-stego-video-stego
name: Video steganography
description: Carve embedded streams and inspect frames/audio from video containers.
category: stego
triggers: [video, mp4, mkv, frame, stego]
tools: [binwalk, strings, exiftool]
artifacts: [.mp4, .mkv, .avi, .mov]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Video stego

## Steps

### 1. Inspect container and carve

```bash
file "{attachment}"
exiftool "{attachment}" 2>/dev/null | head -40
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
strings -a "{attachment}" | grep -aE 'flag|secret|password' | head -60
```

### 2. List extracted streams

```bash
find "{workspace}" -type f -maxdepth 3 -printf '%p %s\n' 2>/dev/null | head -60
grep -RaoE 'flag\{[^}]+\}' "{workspace}" 2>/dev/null | head -20
```

## Expected

An embedded subtitle/audio stream, appended archive, or flag frame.
