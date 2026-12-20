---
id: gap-misc-game-ai
name: Game AI and constraint solving
description: Model game rules/constraints with Z3 or search for a winning strategy.
category: misc
triggers: [game ai, constraint, z3, strategy]
tools: [python3, z3]
artifacts: [.py, .js, .txt, .bin]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-sighunt-f5bacf]
references: [skill:misc-category-overview, skill:challenge-sighunt-f5bacf]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Game AI

## Steps

### 1. Model the game

```python
try:
    from z3 import Int, Solver, sat
except Exception:
    raise SystemExit(0)
move = Int("move")
solver = Solver()
solver.add(move >= 0, move < 100)
print(solver.check())
```

### 2. Inspect the provided game logic

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'flag|win|lose|score|move' | head -60
```

## Expected

A winning move sequence or a model satisfying the game constraints.
