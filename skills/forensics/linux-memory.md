---
id: gap-forensics-linux-memory
name: Linux memory analysis
description: Run Volatility 3 Linux plugins for processes, bash history, network, and modules.
category: forensics
triggers: [linux memory, volatility, memory, bash history]
tools: [volatility3, strings]
artifacts: [.mem, .raw, .lime, .dmp]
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
# Linux memory

## Steps

### 1. Identify and list processes

```bash
file "{attachment}"
volatility3 -f "{attachment}" linux.pslist 2>&1 | head -80
volatility3 -f "{attachment}" linux.bash 2>&1 | head -80
```

### 2. Network and modules

```bash
volatility3 -f "{attachment}" linux.netstat 2>&1 | head -80
volatility3 -f "{attachment}" linux.lsmod 2>&1 | head -60
strings -a "{attachment}" | grep -aE 'flag\{|/bin/sh|curl|wget' | head -60
```

## Expected

Suspicious process, shell history, network endpoint, module, or flag.
