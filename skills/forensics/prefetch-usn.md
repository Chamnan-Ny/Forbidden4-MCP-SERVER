---
id: gap-forensics-prefetch-usn
name: Prefetch, USN, and execution artifacts
description: Scan Windows prefetch/USN/amcache artifacts for executed programs and paths.
category: forensics
triggers: [prefetch, usn, amcache, execution]
tools: [strings, fls, mmls, grep]
artifacts: [.dd, .img, .raw]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-printnightmare-7d0bc7]
references: [skill:forensics-category-overview, skill:challenge-printnightmare-7d0bc7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Prefetch / USN

## Steps

### 1. Identify Windows artifacts

```bash
file "{attachment}"
mmls "{attachment}" 2>/dev/null | head -30
fls -r -p "{attachment}" 2>/dev/null | grep -aiE 'prefetch|usn|amcache|\.pf' | head -60
```

### 2. Scan execution paths

```bash
strings -a "{attachment}" | grep -aiE '\.exe|powershell|cmd\.exe|flag|users\\' | head -120
```

## Expected

Executed program names, user paths, timestamps, or the flag.
