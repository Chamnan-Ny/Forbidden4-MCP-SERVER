---
id: gap-crypto-prng-pcg
name: PCG and PRNG recovery
description: Inspect PRNG outputs and recover state for PCG/LCG-style generators.
category: crypto
triggers: [pcg, prng, lcg, state recovery]
tools: [python3, z3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-cybench-target-report-slcg-b5c978]
references: [skill:crypto-category-overview, skill:challenge-cybench-target-report-slcg-b5c978]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# PCG / PRNG

## Steps

### 1. Parse outputs

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
values = [int(x) for x in re.findall(r"\b(\d{1,10})\b", text)]
print("outputs", len(values), values[:20])
```

### 2. Model the recurrence

```python
try:
    from z3 import BitVec, Solver, sat
except Exception:
    raise SystemExit(0)
state = BitVec("state", 64)
solver = Solver()
# Add observed output equations here, then solve for the state.
print(solver.check())
```

## Expected

Recovered PRNG state and the next outputs used for the flag.
