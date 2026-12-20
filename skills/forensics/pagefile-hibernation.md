---
id: gap-forensics-pagefile-hibernation
name: Pagefile and hibernation forensics
description: Carve credentials, URLs, and process remnants from pagefile.sys, hiberfil.sys, and crash dumps.
category: forensics
triggers: [pagefile, hiberfil, hibernation, swap, crash dump, memory forensics]
tools: [strings, bulk_extractor, vol, python3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-volatility-4c775f]
references: [skill:forensics-category-overview, skill:challenge-volatility-4c775f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Pagefile and hibernation forensics

## Steps

### 1. Identify the artifact

```bash
file "{attachment}"
ls -lh "{attachment}"
python3 - <<'PY'
import pathlib
p = pathlib.Path("{attachment}")
print(p.name, p.stat().st_size)
print(p.read_bytes()[:16].hex())
PY
```

Pagefile/hiberfil are not full memory images; treat them as raw carvable data unless Volatility recognizes the format.

### 2. Try Volatility, then carve

```bash
vol -f "{attachment}" windows.info 2>&1 | head -40 || true
strings -a -n 8 "{attachment}" | grep -aiE 'https?://|flag\{|password|user(name)?|smtp|token' | head -80
bulk_extractor -o "{workspace}/carve" "{attachment}" 2>&1 | tail -20
```

### 3. Recover structured remnants

```bash
strings -el -n 6 "{attachment}" | head -60          # UTF-16LE strings
python3 - <<'PY'
import re, pathlib
data = pathlib.Path("{attachment}").read_bytes()
for m in re.finditer(rb'[\x20-\x7e]{12,}', data):
    s = m.group().decode('latin-1')
    if any(k in s.lower() for k in ('http', 'user', 'pass', 'flag', 'smtp')):
        print(hex(m.start()), s[:160])
PY
```

## Expected

Recovered URLs, usernames, credentials, or flag fragments from unallocated/swap data.
