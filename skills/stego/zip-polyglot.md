---
id: gap-stego-zip-polyglot
name: ZIP polyglot and appended data
description: Detect appended ZIPs/archives and polyglot file structures.
category: stego
triggers: [zip polyglot, appended zip, polyglot, archive]
tools: [file, unzip, binwalk, strings]
artifacts: [.png, .jpg, .pdf, .gif, .bin]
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
# ZIP polyglot

## Steps

### 1. Check for appended ZIP data

```bash
file "{attachment}"
unzip -l "{attachment}" 2>/dev/null | head -60
binwalk "{attachment}" 2>/dev/null | head -60
```

### 2. Carve and inspect

```bash
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f -maxdepth 3 -printf '%p %s\n' 2>/dev/null | head -40
grep -RaoE 'flag\{[^}]+\}' "{workspace}" 2>/dev/null | head -20
```

## Expected

A valid ZIP/archive appended to an image or document, containing the flag.
