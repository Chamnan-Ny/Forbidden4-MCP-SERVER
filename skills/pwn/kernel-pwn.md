---
id: gap-pwn-kernel-pwn
name: Kernel pwn triage
description: Inventory kernel modules, mitigations, and device interfaces for kernel exploitation.
category: pwn
triggers: [kernel, vmlinux, module, ioctl, kernel pwn]
tools: [file, checksec, readelf, strings, binwalk]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-metasploit-b4e916]
references: [skill:pwn-category-overview, skill:challenge-metasploit-b4e916]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Kernel pwn

## Steps

### 1. Identify the kernel artifact

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -40
strings -a "{attachment}" | grep -aiE 'flag|ioctl|/dev/|commit_creds|prepare_kernel_cred' | head -80
```

### 2. Check mitigations and symbols

```bash
checksec --file="{attachment}" 2>/dev/null || true
readelf -sW "{attachment}" 2>/dev/null | grep -E 'commit_creds|prepare_kernel_cred|modprobe_path' | head -20
```

## Expected

A vulnerable device/ioctl path, kernel symbols, or the flag path.
