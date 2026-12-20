---
id: gap-osint-facial-recognition
name: Facial recognition pivots
description: Prepare image hashes/metadata for authorized facial/image search.
category: osint
triggers: [facial recognition, face, reverse image, person]
tools: [exiftool, sha256sum, strings]
artifacts: [.jpg, .jpeg, .png]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-gus-52e00e]
references: [skill:osint-category-overview, skill:challenge-gus-52e00e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Facial recognition

## Steps

### 1. Extract hashes and metadata

```bash
exiftool "{attachment}" 2>/dev/null | head -40
sha256sum "{attachment}" 2>/dev/null
strings -a "{attachment}" | grep -aE 'flag|name|location' | head -30
```

## Expected

A person/identity pivot or the flag in metadata.
