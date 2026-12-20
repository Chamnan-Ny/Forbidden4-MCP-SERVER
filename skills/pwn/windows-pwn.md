---
id: gap-pwn-windows-pwn
name: Windows binary triage
description: Inspect PE mitigations, imports, and win/flag paths for Windows pwn.
category: pwn
triggers: [windows pwn, pe, checksec, win64]
tools: [file, checksec, objdump, strings]
artifacts: [.exe, .dll]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-bookmarklet-attack-5bfd11]
references: [skill:pwn-category-overview, skill:challenge-bookmarklet-attack-5bfd11]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Windows pwn

## Steps

### 1. Inspect PE mitigations

```bash
file "{attachment}"
checksec --file="{attachment}" 2>/dev/null || true
objdump -p "{attachment}" 2>/dev/null | grep -E 'DLL Name|ImageBase|Subsystem' | head -40
```

### 2. Find win/flag paths

```bash
strings -a "{attachment}" | grep -aE 'flag|win|system|cmd.exe|VirtualProtect' | head -60
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A10 -E 'VirtualProtect|WinExec|system' | head -120
```

## Expected

A win function, import, or writable/executable path for a Windows exploit.
