---
id: gap-forensics-apfs
name: APFS image triage
description: Identify APFS containers and scan blocks/strings for deleted or hidden data.
category: forensics
triggers: [apfs, apple, mac, disk image]
tools: [file, binwalk, strings, qemu-img]
artifacts: [.dmg, .img, .raw, .dd]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-capybara-forensics-cd3e2c]
references: [skill:forensics-category-overview, skill:challenge-capybara-forensics-cd3e2c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# APFS

## Steps

### 1. Identify the image

```bash
file "{attachment}"
qemu-img info "{attachment}" 2>/dev/null | head -40
binwalk "{attachment}" 2>/dev/null | head -60
```

### 2. Scan APFS metadata/strings

```bash
strings -a "{attachment}" | grep -aiE 'APFS|flag|Users/|\.ssh|keychain' | head -100
grep -aoE 'flag\{[^}]+\}' "{attachment}" 2>/dev/null | head -20
```

## Expected

APFS volume metadata, user files, keys, or the flag.
