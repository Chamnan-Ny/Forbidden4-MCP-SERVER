---
id: gap-pwn-browser-v8
name: Browser/V8 exploitation
description: Triage V8/d8 challenges and identify addrof/fakeobj primitives.
category: pwn
triggers: [v8, browser, d8, javascript engine, exploit]
tools: [strings, binwalk, python3]
artifacts: [.js, .html, .bin]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-sqlmap-fc162f]
references: [skill:pwn-category-overview, skill:challenge-sqlmap-fc162f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Browser / V8

## Steps

### 1. Identify the engine build

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'V8|d8|version|flag|addrof|fakeobj' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

### 2. Inspect the JS harness

```bash
find "{workspace}" -name '*.js' -o -name '*.html' 2>/dev/null | head -20
```

## Expected

V8 version, exploit primitives, or a flag-readable object path.
