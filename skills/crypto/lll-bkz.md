---
id: gap-crypto-lll-bkz
name: LLL/BKZ lattice tooling
description: Prepare and reduce lattices for Coppersmith/HNP/NTRU attacks.
category: crypto
triggers: [lll, bkz, fpylll, lattice]
tools: [python3]
artifacts: [.txt, .json, .py]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, cryptohack-origami]
references: [skill:crypto-category-overview, skill:cryptohack-origami]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# LLL / BKZ

## Steps

### 1. Check lattice tooling

```bash
python3 -c 'import fpylll; print(fpylll.__version__)' 2>&1 || echo "fpylll not installed"
command -v sage 2>/dev/null || echo "sage not installed"
```

### 2. Build the basis

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1200])
# Construct the integer basis from the challenge equations, then run LLL/BKZ.
```

## Expected

A reduced short vector revealing the small secret/flag.
