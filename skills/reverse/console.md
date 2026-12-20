---
id: gap-reverse-console
name: Game console binaries
description: Triage console executables/ROMs and locate validation or flag data.
category: reverse
triggers: [console, switch, ps4, ps5, nintendo, rom]
tools: [file, strings, binwalk]
artifacts: [.nsp, .xci, .pkg, .elf, .bin]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-cereal-killer-01-reverse-engineering-24be4d]
references: [skill:reverse-category-overview, skill:challenge-cereal-killer-01-reverse-engineering-24be4d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Game console

## Steps

### 1. Identify the container

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'flag|Nintendo|Sony|Switch|PS4|PS5|NCA|ELF' | head -100
```

## Expected

A console executable/ROM, embedded filesystem, or the flag.
