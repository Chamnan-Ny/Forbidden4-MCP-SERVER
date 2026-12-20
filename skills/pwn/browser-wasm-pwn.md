---
id: gap-pwn-browser-wasm-pwn
name: Browser/WASM pwn triage
description: Inspect WASM modules and browser challenge artifacts for memory-corruption surfaces.
category: pwn
triggers: [browser pwn, wasm pwn, v8, javascript engine]
tools: [wasm2wat, strings, file]
artifacts: [.wasm, .js, .html]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-the-art-of-software-security-assessment-6e4d70]
references: [skill:pwn-category-overview, skill:challenge-the-art-of-software-security-assessment-6e4d70]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Browser / WASM pwn

## Steps

### 1. Inspect the module

```bash
file "{attachment}"
wasm2wat "{attachment}" -o "{workspace}/module.wat" 2>/dev/null || true
grep -aE 'memory|table|call_indirect|export|import' "{workspace}/module.wat" 2>/dev/null | head -80
```

### 2. Scan strings and exports

```bash
strings -a "{attachment}" | grep -aE 'flag|memory|grow|offset|function' | head -60
```

## Expected

WASM memory/table primitives and a JS/WASM boundary to corrupt.
