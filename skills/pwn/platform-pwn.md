---
id: gap-pwn-platform-pwn
name: Windows kernel, macOS, RISC-V, MIPS pwn
description: Triage non-Linux/non-x64 kernel and userland pwn targets.
category: pwn
triggers: [windows kernel, macos pwn, risc-v, mips, kernel]
tools: [file, checksec, readelf, strings]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-json-net-deserialization-7860f0]
references: [skill:pwn-category-overview, skill:challenge-json-net-deserialization-7860f0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Platform pwn

## Steps

### 1. Identify architecture and mitigations

```bash
file "{attachment}"
checksec --file="{attachment}" 2>/dev/null || true
readelf -hW "{attachment}" 2>/dev/null | head -20
```

### 2. Scan platform-specific symbols

```bash
strings -a "{attachment}" | grep -aiE 'flag|commit_creds|prepare_kernel_cred|IOSurface|MIPS|RISC-V' | head -80
```

## Expected

Kernel/userland symbols and architecture-specific gadget paths.
