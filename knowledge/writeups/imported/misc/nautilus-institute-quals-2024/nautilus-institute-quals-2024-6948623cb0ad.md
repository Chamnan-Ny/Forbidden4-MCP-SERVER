# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BD1B8249CD7E5B9`
> Repository: Nautilus-Institute/quals-2024
> Original path: amib/solver/solve.py
> Source: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/amib/solver/solve.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2024
**Difficulty:** 

## Description

Automatic solver for Lights Out puzzles.
Currently only square grids are supported.

Includes a Gauss-Jordan elimination method for matrices
defined on arbitrary fields. In particular, the function
GF2inv inverts a matrix defined over the Galois Field GF(2) and
determines its null-space.

## Concept

Automatic solver for Lights Out puzzles.
Currently only square grids are supported.

Includes a Gauss-Jordan elimination method for matrices
defined on arbitrary fields. In particular, the function
GF2inv inverts a matrix defined over the Galois Field GF(2) and
determines its null-space.

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Tools

numpy

## Phases

### analysis: Review the documented script

Automatic solver for Lights Out puzzles.
Currently only square grids are supported.

Includes a Gauss-Jordan elimination method for matrices
defined on arbitrary fields. In particular, the function
GF2inv inverts a matrix defined over the Galois Field GF(2) and
determines its null-space.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
# https://github.com/pmneila/Lights-Out

"""
Automatic solver for Lights Out puzzles.
Currently only square grids are supported.

Includes a Gauss-Jordan elimination method for matrices
defined on arbitrary fields. In particular, the function
GF2inv inverts a matrix defined over the Galois Field GF(2) and
determines its null-space.
"""

from operator import add
from itertools import chain, combinations
from functools import reduce

import numpy as np
from scipy import ndimage

class GF2:
    """Galois field GF(2)."""
    
    def __init__(self, a=0):
        self.value = int(a) & 1
    
    def __add__(self, rhs):
        return GF2(self.value + GF2(rhs).value)
    
    def __mul__(self, rhs):
        return GF2(self.value * GF2(rhs).value)
    
    def __sub__(self, rhs):
        return GF2(self.value - GF2(rhs).value)
    
    def __truediv__(self, rhs):
        return GF2(self.value / GF2(rhs).value)
    
    def __repr__(self):
        return str(self.value)
    
    def __eq__(self, rhs):
        if isinstance(rhs, GF2):
            return self.value == rhs.value
        return self.value == rhs
    
    def __le__(self, rhs):
        if isinstance(rhs, GF2):
            return self.value  0:
        null_vectors = E[:, -nulldim:]
        null_vectors[-nulldim:, :] = GF2array(np.eye(nulldim))
        null_vectors = np.int_(null_vectors.T)
    
    return inverse, null_vectors

def lightsoutbase(n):
    """Base of the LightsOut problem of size (n,n)"""
    a = np.eye(n*n)
    a = np.reshape(a, (n*n, n, n))
    a = np.array(list(map(ndimage.binary_dilation, a)))
    return np.reshape(a, (n*n, n*n))

def powerset(iterable):
    "powerset([1,2,3]) --> () (1,) (2,) (3,) (1,2) (1,3) (2,3) (1,2,3)"
    s = list(iterable)
    return chain.from_iterable(combinations(s, r) for r in range(len(s)+1))

class LightsOut:
    """Lights-Out solver."""
    
    def __init__(self, size=5):
        self.n = size
        self.base = lightsoutbase(self.n)
        self.invbase, self.null_vectors = GF2inv(self.base)
    
    def solve(self, b):
        b = np.asarray(b)
        assert b.shape[0] == b.shape[1] == self.n, "incompatible shape"
        
        if not self.issolvable(b):
            raise ValueError("The given setup is not solvable")
        
        # Find the base solution.
        first = np.dot(self.invbase, b.ravel()) & 1
        
        # Given a solution, we can find more valid solutions
        # adding any combination of the null vectors.
        # Find the solution with the minimum number of 1's.
        solutions = [(first + reduce(add, nvs, 0)) & 1 for nvs in powerset(self.null_vectors)]
        final = min(solutions, key=lambda x: x.sum())
        return np.reshape(final, (self.n, self.n))
    
    def issolvable(self, b):
        """Determine if the given configuration is solvable.
        
        A configuration is solvable if it is orthogonal to
        the null vectors of the base.
        """
        b = np.asarray(b)
        assert b.shape[0] == b.shape[1] == self.n, "incompatible shape"
        b = b.ravel()
        p = [np.dot(x, b) & 1 for x in self.null_vectors]
        return not any(p)

def key_from_sol(sol: str, flag: str) -> bytes:
    key = b""
    breakpoint()
    for i, (ch0, ch1) in enumerate(zip(sol, flag)):
        key_byte = (ord(ch0) ^ ord(ch1)) + i
        key_byte = (key_byte > 5)
        key_byte &= 0xff
        key += bytes([key_byte])
    return key

def main():
    """Example."""
    n = 7

    lo = LightsOut(n)
    b = np.array([[1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1],
                  [1, 1, 1, 1, 1, 1, 1]])
    bsol = lo.solve(b)
    print("The solution of\n{}\nis\n{}".format(b, bsol))

    # translate bsol to the intended solution
    sol = ""
    for y in range(n):
        for x in range(n):
            if bsol[x, y] == 1:
                sol += f"{y * n + x:02}"
    print(sol)

    intended_flag = "<REDACTED_FLAG>"
    #  it's actually "<REDACTED_FLAG>               " after ljust
    assert len(intended_flag) <= len(sol)
    intended_flag = intended_flag.ljust(len(sol), " ")

    print(intended_flag)
    print(len(sol), len(intended_flag))

    key = key_from_sol(sol, intended_flag)
    print(f"Key: {key}")

    vb_str = [ ]
    for k_char in key:
        vb_str.append(f"Chr(&H{k_char:02x})")
    print(" & ".join(vb_str))

if __name__ == '__main__':
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2024`
- Path: `amib/solver/solve.py`
- Commit: `5e15c5e1a2cb100f86c22e759536327e23af5bf8`
- URL: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/amib/solver/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
