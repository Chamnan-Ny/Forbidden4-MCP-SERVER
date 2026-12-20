---
id: gap-reverse-ios
name: iOS app triage
description: Inspect Mach-O/fat binaries, entitlements, and strings from iOS apps.
category: reverse
triggers: [ios, mach-o, ipa, entitlements]
tools: [file, strings, binwalk, unzip]
artifacts: [.ipa, .app, .macho]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# iOS

## Steps

### 1. Unpack and identify

```bash
file "{attachment}"
unzip -l "{attachment}" 2>/dev/null | head -60
binwalk "{attachment}" 2>/dev/null | head -40
```

### 2. Scan Mach-O strings

```bash
strings -a "{attachment}" | grep -aE 'flag|correct|wrong|keychain|http' | head -100
```

## Expected

A Mach-O binary, entitlements, hardcoded URL/key, or the flag.
