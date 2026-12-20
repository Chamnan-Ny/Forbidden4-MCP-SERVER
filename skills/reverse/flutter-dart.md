---
id: gap-reverse-flutter-dart
name: Flutter/Dart reversing
description: Find libapp.so, Flutter assets, and Dart snapshot strings.
category: reverse
triggers: [flutter, dart, libapp.so, snapshot]
tools: [strings, binwalk, file]
artifacts: [.apk, .zip, .bin]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-zerion-malware-1315-solves-50-points-a69241]
references: [skill:reverse-category-overview, skill:challenge-zerion-malware-1315-solves-50-points-a69241]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Flutter / Dart

## Steps

### 1. Locate Flutter artifacts

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f \( -name 'libapp.so' -o -path '*flutter_assets*' \) -printf '%p %s\n' 2>/dev/null | head -30
```

### 2. Scan snapshot strings

```bash
strings -a "{attachment}" | grep -aE 'flag|dart|package:|correct|wrong' | head -80
```

## Expected

Dart snapshot strings, asset paths, or the flag.
