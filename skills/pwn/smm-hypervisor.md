---
id: gap-pwn-smm-hypervisor
name: SMM and hypervisor exploitation
description: Triage SMM/hypervisor firmware and identify SMI/VM-exit surfaces.
category: pwn
triggers: [smm, hypervisor, smi, vmexit, uefi]
tools: [binwalk, strings, file]
artifacts: [.bin, .rom, .fd, .cap]
requires: [attachment]
auto: true
trusted: true
priority: 78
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
# SMM / hypervisor

## Steps

### 1. Identify the firmware image

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
find "{workspace}" -type f -maxdepth 4 -printf '%p %s\n' 2>/dev/null | head -60
```

### 2. Scan SMI/VM-exit code

```bash
strings -a "{attachment}" | grep -aiE 'SMI|SMM|VMExit|hypervisor|flag' | head -100
```

## Expected

An SMI handler, VM-exit handler, or the flag in firmware.
