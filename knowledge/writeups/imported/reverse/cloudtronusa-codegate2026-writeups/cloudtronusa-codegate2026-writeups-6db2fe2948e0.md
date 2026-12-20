# rev/greybox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9F9B16049ECF5EA`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: rev/greybox.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/greybox.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is a reverse engineering task built around a custom VM hidden behind glibc FILE internals. The provided prob binary reads a 64-byte input, then abuses fake FILE objects so that glibc's stream cleanup code dispatches into VM handlers when the program exits. The target file is the VM bytecode. If the VM finishes with m[7] == 0, the binary prints: <REDACTED_FLAG> That means the flag body is the exact 64-byte input, so the entire problem reduces to recovering the one input that makes the VM accept. Also: the Dockerfile matters. On a normal host glibc, the fake FILE trick can abort with Fatal error: glibc detected an invalid stdio handle. Running in the supplied Ubuntu 24.04 environment avoids that and matches the intended behavior.

## Concept

This challenge is a reverse engineering task built around a custom VM hidden behind glibc FILE internals. The provided prob binary reads a 64-byte input, then abuses fake FILE objects so that glibc's stream cleanup code dispatches into VM handlers when the program exits. The target file is the VM bytecode. If the VM finishes with m[7] == 0, the binary prints: <REDACTED_FLAG> That means the flag body is the exact 64-byte input, so the entire problem reduces to recovering the one input that makes the VM accept. Also: the Dockerfile matters. On a normal host glibc, the fake FILE trick can abort with Fatal error: glibc detected an invalid stdio handle. Running in the supplied Ubuntu 24.04 environment avoids that and matches the intended behavior.

## Objective

Reproduce the documented solution for rev/greybox and recover the flag.

## Prerequisites

- Install: python3 -m pip install --user z3-solver

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Final Solve
- Final Solve (command 2)

## Tools

python, objdump, file, z3

## Phases

### exploitation: Final Solve

Run:

```python
#!/usr/bin/env python3

from pathlib import Path
import sys

try:
    from z3 import BitVec, BitVecVal, If, LShR, Solver, sat
except ImportError as exc:
    raise SystemExit(
        "missing dependency: z3-solver\n"
        "install with: python3 -m pip install --user z3-solver"
    ) from exc

STATE_WORDS = 0x430 // 4

def load_program() -> bytes:
    root = Path(__file__).resolve().parent
    candidates = [
        root / "work" / "deploy" / "target",
        root / "target",
        root / "work" / "target",
    ]
    if len(sys.argv) > 1:
        candidates.insert(0, Path(sys.argv[1]).resolve())
    for path in candidates:
        if path.exists():
            return path.read_bytes()
    raise SystemExit("target file not found")

def emulate_trace(program: bytes) -> list[tuple[int, int, int]]:
    mem = [0] * STATE_WORDS
    mem[9] = 0x100
    for i in range(16):
        mem[12 + i] = 0x41414141

    parity = 1
    trace = []

    for _ in range(100000):
        pc = mem[8] & 0xFFFFFFFF
        opcode = program[pc]
        idx = opcode + parity - 3
        trace.append((pc, parity, idx))

        if idx == 0:
            mem[8] = (pc + 1) & 0xFFFFFFFF
        elif idx == 1:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = mem[b] & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 2:
            a = program[pc + 1]
            imm = int.from_bytes(program[pc + 2 : pc + 6], "little")
            mem[a] = imm
            mem[8] = (pc + 6) & 0xFFFFFFFF
        elif idx == 5:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = mem[12 + b] & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 6:
            a, b = program[pc + 1], program[pc + 2]
            mem[12 + b] = mem[a] & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 7:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = (mem[a] + mem[b]) & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 8:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = (mem[a] - mem[b]) & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 9:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = (mem[a] * mem[b]) & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 10:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] &= mem[b]
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 11:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] |= mem[b]
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 12:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] ^= mem[b]
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 13:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = (mem[a] > (mem[b] & 31)) & 0xFFFFFFFF
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 15:
            a, b = program[pc + 1], program[pc + 2]
            mem[7] = 1 if mem[a] != mem[b] else 0
            mem[8] = (pc + 3) & 0xFFFFFFFF
        elif idx == 16:
            off = int.from_bytes(program[pc + 1 : pc + 5], "little")
            mem[8] = (pc + off) & 0xFFFFFFFF
        elif idx == 17:
            off = int.from_bytes(program[pc + 1 : pc + 5], "little")
            mem[8] = ((pc + off) if mem[7] else (pc + 5)) & 0xFFFFFFFF
        elif idx == 18:
            return trace
        else:
            raise SystemExit(f"unexpected opcode path: pc={pc} parity={parity} idx={idx}")

        parity ^= 1

    raise SystemExit("trace did not terminate")

def solve(program: bytes, trace: list[tuple[int, int, int]]) -> bytes:
    mem = [BitVecVal(0, 32) for _ in range(STATE_WORDS)]
    mem[9] = BitVecVal(0x100, 32)
    words = [BitVec(f"x{i}", 32) for i in range(16)]
    for i, word in enumerate(words):
        mem[12 + i] = word

    for step, (pc, _parity, idx) in enumerate(trace):
        if idx == 18:
            break

        if idx == 0:
            mem[8] = BitVecVal((pc + 1) & 0xFFFFFFFF, 32)
        elif idx == 1:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = mem[b]
            mem[8] = BitVecVal((pc + 3) & 0xFFFFFFFF, 32)
        elif idx == 2:
            a = program[pc + 1]
            imm = int.from_bytes(program[pc + 2 : pc + 6], "little")
            mem[a] = BitVecVal(imm, 32)
            mem[8] = BitVecVal((pc + 6) & 0xFFFFFFFF, 32)
        elif idx == 5:
            a, b = program[pc + 1], program[pc + 2]
            mem[a] = mem[12 + b]
            mem[8] = BitVecVal((pc + 3) & 0xFFFFFFFF, 32)
        elif idx == 6:
            a, b = program[pc + 1], program[pc + 2]
            mem[12 + b] = mem[a]
            mem[8] = B
```

### exploitation: Final Solve (command 2)

Run:

```bash
python3 -m pip install --user z3-solver
python3 solve.py
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `rev/greybox.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/greybox.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
