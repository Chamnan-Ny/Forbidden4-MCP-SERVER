---
id: gap-misc-quantum-mainframe
name: Quantum and mainframe puzzles
description: Triage quantum circuits/mainframe job dumps and recover measured bits.
category: misc
triggers: [quantum, qasm, mainframe, cobol]
tools: [file, strings, binwalk]
artifacts: [.qasm, .py, .bin, .txt]
requires: [attachment]
auto: true
trusted: true
priority: 77
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-offline-koth-machine-f244c8]
references: [skill:misc-category-overview, skill:challenge-offline-koth-machine-f244c8]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Quantum / mainframe

## Steps

### 1. Identify the artifact

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'OPENQASM|qiskit|COBOL|JCL|flag' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

## Expected

Circuit measurements, job output, or the flag.
