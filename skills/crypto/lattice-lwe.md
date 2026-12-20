---
id: gap-crypto-lattice-lwe
name: Lattice and LWE
description: Model small LWE/lattice instances and solve with z3 when dimensions are small.
category: crypto
triggers: [lattice, lwe, ntru, coppersmith, z3]
tools: [python3, z3]
artifacts: [.txt, .json, .py]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-letter-soup-crypto-a9283d]
references: [skill:crypto-category-overview, skill:challenge-letter-soup-crypto-a9283d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Lattice / LWE

## Steps

### 1. Parse the instance

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1200])
# Collect A, b, q, and secret bounds from the challenge text.
```

### 2. Solve a small instance with z3

```python
from pathlib import Path
try:
    from z3 import Int, Solver, sat
except Exception as exc:
    print("z3 missing", exc)
    raise SystemExit(0)
# Replace with the parsed equations:
x = Int("x")
solver = Solver()
solver.add(x >= 0, x < 1000)
print(solver.check())
```

## Expected

A recovered small secret vector, or parameters for fpylll/BKZ.
