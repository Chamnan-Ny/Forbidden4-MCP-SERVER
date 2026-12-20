---
id: gap-forensics-windows-memory
name: Windows memory forensics
description: Run Volatility 3 Windows plugins for processes, injection, registry, and network.
category: forensics
triggers: [windows memory, volatility windows, memory]
tools: [volatility3, strings]
artifacts: [.mem, .raw, .vmem, .dmp]
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# Windows memory

## Steps

### 1. Identify and list processes

```bash
file "{attachment}"
volatility3 -f "{attachment}" windows.info 2>&1 | head -40
volatility3 -f "{attachment}" windows.pslist 2>&1 | head -80
volatility3 -f "{attachment}" windows.malfind 2>&1 | head -100
```

### 2. Registry/network/strings

```bash
volatility3 -f "{attachment}" windows.netscan 2>&1 | head -80
volatility3 -f "{attachment}" windows.registry.hivelist 2>&1 | head -60
strings -a "{attachment}" | grep -aE 'flag\{|powershell|cmd.exe' | head -60
```

## Expected

Injected process, registry value, network endpoint, or the flag.
