---
id: misc-constraint-solvers-games-esolangs
name: Constraint solvers, game theory, and esolang workflows
description: "Encode puzzles/games/VM constraints into Z3, MILP, CP-SAT, or minimax/game-theory models and build esolang interpreters to recover hidden outputs."
category: misc
triggers: ["z3", "smt", "cp-sat", "milp", "constraint solving", "game theory", "minimax", "esolang", "puzzle", "sudoku", "nonogram", "brainfuck", "befunge"]
tools: ["python3"]
optional_tools: ["z3", "python3", "ortools"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-esolang-solver]
references: [skill:misc-category-overview, skill:gap-misc-esolang-solver]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Constraint solvers, game theory, and esolang workflows

Use when a challenge is a logic/game/combinatorial puzzle, unusual language, or
program whose validation can be expressed as constraints.

## Workflow

1. **Formalize the problem**: define variables, domains, hard constraints,
   objective, and output format; strip story/UI noise and extract exact rules
   from source/description.
2. **Choose the solver**: Z3/SMT for bitvector/array/string/logical constraints;
   CP-SAT/MILP for scheduling/assignment/optimization; custom DP/search for
   graph/game state; minimax/alpha-beta/Nash for adversarial games (include
   memoization and symmetry breaking).
3. **Encode incrementally**: test satisfiability on small cases, add constraints
   in layers, use assumptions/unsat cores to debug wrong rules, and avoid
   exponential search where a propagator/ordering helps.
4. **Esolangs/custom interpreters**: identify syntax/semantics (Brainfuck,
   Befunge, Whitespace, Malbolge-like, bespoke), write/execute an interpreter
   safely in the sandbox, instrument output/tape transitions, and invert or
   trace to the accepted input.
5. **Verify**: feed the recovered solution to the original checker/validator and
   capture its success output; save the solver model and extracted constraints.

## Guardrails

Cap solver time/memory, avoid running untrusted code outside sandbox, and do
not claim a solution from an approximate heuristic unless the checker accepts it.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["z3", "solver", "constraint", "minimax", "brainfuck", "bf", "befunge", "whitespace", "puzzle", "sudoku", "game", "board"]
optional = ["z3", "python3", "ortools"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
