---
id: gap-reverse-lua
name: Lua bytecode reversing
description: Identify Lua bytecode, extract constants, and recover validation strings.
category: reverse
triggers: [lua, luac, bytecode, script]
tools: [file, strings, binwalk]
artifacts: [.lua, .luac, .bin]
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
# Lua

## Steps

### 1. Identify bytecode

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'Lua|flag|correct|wrong|password' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

### 2. Extract constants

```bash
strings -a -n 3 "{attachment}" | head -120
```

## Expected

Lua constants/strings or a bytecode version to feed to an unluac-style tool.
