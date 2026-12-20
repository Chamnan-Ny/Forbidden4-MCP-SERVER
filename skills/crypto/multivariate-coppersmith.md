---
id: gap-crypto-multivariate-coppersmith
name: Multivariate Coppersmith
description: Recover small roots of multivariate RSA polynomials.
category: crypto
triggers: [multivariate coppersmith, small roots, lattice, rsa]
tools: [python3]
artifacts: [.txt, .py, .json]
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
# Multivariate Coppersmith

## Steps

### 1. Parse the polynomial system

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1500])
# Identify the multivariate polynomial and small-root bounds.
```

### 2. Build the lattice

```bash
# Use Sage/fpylll with the Howgrave-Graham construction.
echo "Requires Sage or fpylll; use the challenge bounds for the lattice size."
```

## Expected

The small roots, then the flag.
