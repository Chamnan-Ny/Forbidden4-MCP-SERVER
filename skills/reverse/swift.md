---
id: gap-reverse-swift
name: Swift binary reversing
description: Inspect Swift metadata, mangled symbols, and strings.
category: reverse
triggers: [swift, mach-o, demangle]
tools: [file, strings, binwalk]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 80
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
# Swift

## Steps

### 1. Identify Swift metadata

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'Swift|_Tt|flag|correct|wrong' | head -100
binwalk "{attachment}" 2>/dev/null | head -40
```

## Expected

Swift class/method names, validation strings, or the flag.
