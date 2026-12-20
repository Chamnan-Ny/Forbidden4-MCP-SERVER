# sat solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA36C16A1560DF04`
> Repository: TechDudie/uiuctf2026
> Original path: d-side/sat_solve.py
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/d-side/sat_solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

# Variable 1 is intentionally unused so -1 can represent a constant # true bit inside this encoder without colliding with a real literal.

## Concept

# Variable 1 is intentionally unused so -1 can represent a constant # true bit inside this encoder without colliding with a real literal.

## Objective

Use the documented sat solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sat solve
- miscellaneous

## Phases

### analysis: Review the documented script

# Variable 1 is intentionally unused so -1 can represent a constant # true bit inside this encoder without colliding with a real literal.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sat solve

Run the documented sat solve script with challenge-specific values.

```python
from __future__ import annotations

import argparse
import time

try:
    import pycryptosat
except ImportError:
    pycryptosat = None

import fastunit
import solve

class Encoder:
    def __init__(self):
        if pycryptosat is None:
            raise RuntimeError("pycryptosat is not installed")
        self.s = pycryptosat.Solver()
        # Variable 1 is intentionally unused so -1 can represent a constant
        # true bit inside this encoder without colliding with a real literal.
        self.nvars = 1

    def var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add_clause(self, lits):
        out = []
        for lit in lits:
            if lit == -1:
                return
            if lit == 0:
                continue
            out.append(int(lit))
        self.s.add_clause(out)

    def add_xor(self, lits, rhs: bool):
        out = []
        r = bool(rhs)
        for lit in lits:
            if lit == 0:
                continue
            if lit == -1:
                r = not r
            elif lit  a & b
        self.add_clause([-a, -b, z])
        self.add_clause([a, -z])
        self.add_clause([b, -z])
        return z

    def elem_const(self, val: int):
        return [self.const_bit((val >> i) & 1) for i in range(4)]

    def elem_var(self, name: str):
        return [self.var() for _ in range(4)]

    def elem_eq_const(self, elem, val: int):
        for i, bit in enumerate(elem):
            want = (val >> i) & 1
            if bit == 0:
                if want:
                    self.add_clause([])
            elif bit == -1:
                if not want:
                    self.add_clause([])
            else:
                self.add_clause([bit if want else -bit])

    def elem_allowed(self, elem, allowed):
        allowed = set(allowed)
        for val in range(16):
            if val in allowed:
                continue
            clause = []
            for i, bit in enumerate(elem):
                valbit = (val >> i) & 1
                # At least one bit differs from val.
                if bit == 0:
                    if valbit == 1:
                        clause.append(-1)  # already differs
                        break
                elif bit == -1:
                    if valbit == 0:
                        clause.append(-1)
                        break
                else:
                    clause.append(bit if valbit == 0 else -bit)
            self.add_clause(clause)

    def elem_add(self, a, b):
        return [self.xor_bit([x, y]) for x, y in zip(a, b)]

    def elem_mul(self, a, b):
        p = []
        for k in range(7):
            terms = []
            for i in range(4):
                j = k - i
                if 0  x XOR y = 0
                self.add_xor([x, y], False)

    def series_add(self, a, b):
        return [self.elem_add(x, y) for x, y in zip(a, b)]

    def series_shift(self, a, k, n):
        if k >= n:
            return self.series_const((), n)
        return self.series_const((), k) + a[: n - k]

    def series_mul(self, a, b):
        n = len(a)
        out = []
        for i in range(n):
            coeff_terms = [[] for _ in range(4)]
            for j in range(i + 1):
                prod = self.elem_mul(a[j], b[i - j])
                for bit in range(4):
                    coeff_terms[bit].append(prod[bit])
            out.append([self.xor_bit(coeff_terms[bit]) for bit in range(4)])
        return out

    def series_square(self, a):
        n = len(a)
        out = self.series_const((), n)
        for i, elem in enumerate(a):
            j = 2 * i
            if j  0 and model[bit]):
            val |= 1 << i
    return val

def labels(model, SD, DB):
    mu3 = list(solve.MU3)
    beta4 = list(solve.BETA4)
    d = [mu3.index(elem_value(model, SD[k][0])) for k in range(1, 33)]
    b = [beta4.index(elem_value(model, DB[k][0])) for k in range(1, 32)]
    return d, b

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", "--precision", type=int, default=12)
    ap.add_argument("-b", "--branch", type=int, default=None)
    args = ap.parse_args()
    branches = [args.branch] if args.branch is not None else range(len(fastunit.ys_from_out(args.precision)))
    for branch in branches:
        t0 = time.time()
        enc, X, Y, SD, DB = build(args.precision, branch)
        print("branch", branch, "built", "vars", enc.nvars, "time", f"{time.time()-t0:.2f}s", flush=True)
        t1 = time.time()
        sat, model = enc.s.solve()
        print("branch", branch, "sat", sat, "solve", f"{time.time()-t1:.2f}s", flush=True)
        if sat:
            d, b = labels(model, SD, DB)
            print("D", d)
            print("B", b)

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `d-side/sat_solve.py`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/d-side/sat_solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
