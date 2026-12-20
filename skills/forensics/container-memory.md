---
id: gap-forensics-container-memory
name: Container/hypervisor memory
description: Inspect container/hypervisor memory images for processes, secrets, and escapes.
category: forensics
triggers: [container memory, docker, hypervisor, vm memory]
tools: [volatility3, strings, docker]
artifacts: [.mem, .raw, .vmem, .dmp]
requires: [attachment]
auto: true
trusted: true
priority: 80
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
# Container / hypervisor memory

## Steps

### 1. Identify the image

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'docker|containerd|kube|flag\{|secret' | head -100
```

### 2. Volatility if a VM memory image

```bash
volatility3 -f "{attachment}" windows.pslist 2>&1 | head -40 || volatility3 -f "{attachment}" linux.pslist 2>&1 | head -40
```

## Expected

Container process, mounted secrets, escape path, or the flag.
