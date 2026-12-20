---
id: gap-misc-sat-milp-cp-sat
name: SAT, MILP, and CP-SAT solving
description: Encode a combinatorial challenge as SAT/SMT or CP-SAT and solve it with z3 or OR-Tools.
category: misc
triggers: [sat, smt, milp, cp-sat, constraint, z3, assignment, jigsaw]
tools: [python3, z3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 74
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-crypto1a-f1c4cc]
references: [skill:misc-category-overview, skill:challenge-crypto1a-f1c4cc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [ortools]
---
# SAT, MILP, and CP-SAT solving

## Steps

### 1. Write the model with z3

```python
from z3 import *
xs = [Int(f"x{i}") for i in range(<n>)]
s = Solver()
s.add([And(x >= 0, x < <bound>) for x in xs])
s.add(<constraints>)
print(s.check())
print([s.model()[x] for x in xs] if s.check() == sat else "unsat")
```

### 2. Or use OR-Tools CP-SAT for assignment problems

```python
from ortools.sat.python import cp_model
m = cp_model.CpModel()
x = [m.NewIntVar(0, <bound>, f"x{i}") for i in range(<n>)]
m.AddAllDifferent(x)
m.Add(<constraints>)
s = cp_model.CpSolver(); s.Solve(m)
print([s.Value(v) for v in x])
```

### 3. Extract and verify

Map the solver values back to the challenge's encoding (coordinates, characters, moves), then run the checker or decode the flag. If the model is too slow, add symmetry breaking, tighten bounds, or switch to a SAT encoding.

## Expected

A satisfying assignment that maps to the flag or unlocks the checker.
