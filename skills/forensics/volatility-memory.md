---
id: gap-forensics-volatility-memory
name: Volatility memory analysis
description: Identify a memory image and enumerate processes, network connections, command lines, and strings.
category: forensics
triggers: [volatility, memory, memory dump, process injection]
tools: [volatility3, strings, file]
artifacts: [.mem, .raw, .vmem, .dmp]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-brim-f1d37e]
references: [skill:forensics-category-overview, skill:challenge-brim-f1d37e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Volatility memory

## Steps

### 1. Identify the image and processes

```bash
file "{attachment}"
volatility3 -f "{attachment}" windows.info 2>&1 | head -50
volatility3 -f "{attachment}" windows.pslist 2>&1 | head -80
```

### 2. Network, command lines, and strings

```bash
volatility3 -f "{attachment}" windows.netscan 2>&1 | head -80
volatility3 -f "{attachment}" windows.cmdline 2>&1 | head -80
strings -a "{attachment}" | grep -aE 'flag\{|powershell|cmd.exe' | head -60
```

## Expected

Suspicious process, injected memory, command line, network endpoint, or flag.
