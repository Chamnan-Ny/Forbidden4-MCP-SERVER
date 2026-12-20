---
id: gap-pwn-arm-pwn
name: ARM/AArch64 pwn triage
description: Identify architecture, mitigations, and gadgets for ARM/AArch64 binaries.
category: pwn
triggers: [arm, aarch64, qemu, cross architecture]
tools: [file, readelf, qemu-arm, ROPgadget, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-sqlmap-fc162f]
references: [skill:pwn-category-overview, skill:challenge-sqlmap-fc162f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ARM / AArch64

## Steps

### 1. Identify the target

```bash
file "{attachment}"
readelf -hW "{attachment}" 2>/dev/null | head -20
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'win|system|execve' | head -20
```

### 2. Run and find gadgets under QEMU

```bash
qemu-arm -L /usr/arm-linux-gnueabihf "{attachment}" 2>&1 | head -20 || true
ROPgadget --binary "{attachment}" --only 'pop|ret|bx|blx' 2>/dev/null | head -50
```

## Expected

Architecture/mitigations and ARM/AArch64 gadgets or a win function.
