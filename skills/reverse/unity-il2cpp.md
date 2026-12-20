---
id: gap-reverse-unity-il2cpp
name: Unity IL2CPP reversing
description: Locate global-metadata.dat and libil2cpp, then recover class/method names.
category: reverse
triggers: [unity, il2cpp, global-metadata, libil2cpp]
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
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Unity IL2CPP

## Steps

### 1. Find metadata and native library

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f \( -name 'global-metadata.dat' -o -name 'libil2cpp.so' \) -printf '%p %s\n' 2>/dev/null | head -20
```

### 2. Extract names

```bash
strings -a "{attachment}" | grep -aE 'Assembly-CSharp|global-metadata|il2cpp|flag' | head -80
```

## Expected

IL2CPP metadata and a method/class name or string containing the flag.
