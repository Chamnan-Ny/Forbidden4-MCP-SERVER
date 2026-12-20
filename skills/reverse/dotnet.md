---
id: gap-reverse-dotnet
name: .NET reverse engineering
description: Inspect .NET metadata, IL, and strings with monodis and UTF-16 extraction.
category: reverse
triggers: [.net, dotnet, cil, monodis, managed]
tools: [file, strings, monodis]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# .NET

## Steps

### 1. Identify and dump IL

```bash
file "{attachment}"
monodis "{attachment}" 2>/dev/null | head -200
strings -el "{attachment}" | grep -aE 'flag|correct|wrong|password' | head -60
```

### 2. Inspect metadata strings

```bash
strings -a "{attachment}" | grep -aE 'System\.|Main|Verify|Flag' | head -80
```

## Expected

CIL validation logic, a hardcoded comparison, or the flag.
