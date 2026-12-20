---
id: gap-misc-z3-constraints
name: Z3 constraint solving
description: Translate parsed integer constraints into Z3 and print a satisfying model.
category: misc
triggers: [z3, constraint, solver, equations]
tools: [python3, z3]
artifacts: [.txt, .py, .json]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, script-solver-0726ba]
references: [skill:misc-category-overview, skill:script-solver-0726ba]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Z3 constraints

## Steps

### 1. Solve a constraint template

```python
from pathlib import Path
try:
    from z3 import Int, Solver, sat
except Exception as exc:
    print("z3 missing", exc)
    raise SystemExit(0)

text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1000])
# Edit these constraints to match the challenge equations:
x = Int("x")
y = Int("y")
solver = Solver()
solver.add(x + y == 100, x - y == 2, x > 0, y > 0)
if solver.check() == sat:
    model = solver.model()
    print("x", model[x], "y", model[y])
```

## Expected

A model satisfying the challenge constraints; convert the numbers to the flag.
