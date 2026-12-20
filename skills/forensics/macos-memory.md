---
id: gap-forensics-macos-memory
name: macOS memory forensics
description: Run Volatility 3 macOS plugins for processes, sockets, and bash history.
category: forensics
triggers: [macos memory, volatility mac, memory]
tools: [volatility3, strings]
artifacts: [.mem, .raw, .vmem, .dmp]
requires: [attachment]
auto: true
trusted: true
priority: 81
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
# macOS memory

## Steps

### 1. Identify and list processes

```bash
file "{attachment}"
volatility3 -f "{attachment}" mac.pslist 2>&1 | head -80
volatility3 -f "{attachment}" mac.netstat 2>&1 | head -80
```

### 2. Scan strings

```bash
volatility3 -f "{attachment}" mac.bash 2>&1 | head -80
strings -a "{attachment}" | grep -aE 'flag\{|/bin/sh|curl' | head -60
```

## Expected

Suspicious process, shell history, network endpoint, or the flag.
