---
id: gap-pwn-ebpf
name: eBPF and BPF exploitation
description: Triage eBPF programs/verifier bugs and kernel helper abuse.
category: pwn
triggers: [ebpf, bpf, verifier, kernel]
tools: [readelf, strings, objdump]
artifacts: [.o, .bpf, .elf]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-metasploit-b4e916]
references: [skill:pwn-category-overview, skill:challenge-metasploit-b4e916]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [bpftool]
---
# eBPF / BPF

## Steps

### 1. Identify the BPF artifact

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'BPF|eBPF|verifier|map|flag' | head -80
readelf -sW "{attachment}" 2>/dev/null | grep -iE 'bpf|map|flag' | head -40
```

### 2. Inspect program/map operations

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B3 -A8 -E 'bpf|map|call' | head -120
```

## Expected

A verifier bug, map primitive, or helper path to kernel memory/flag.
