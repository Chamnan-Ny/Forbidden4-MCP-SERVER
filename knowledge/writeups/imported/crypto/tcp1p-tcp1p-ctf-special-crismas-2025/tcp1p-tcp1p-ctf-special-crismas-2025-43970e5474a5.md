# CTF Writeup — Recovering 12‑byte Secret Blocks from Decimal Fraction Hints

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B63EDCED366560A`
> Repository: TCP1P/TCP1P-CTF-Special-Crismas-2025
> Original path: Crypto/y33tflag/solver/writeup.md
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Crypto/y33tflag/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** TCP 1 P CTF Special Crismas 2025
**Difficulty:** 

## Description

Recover each 12‑byte secret (i.e. 96‑bit integer) and reconstruct the flag. The provided solver uses lattice reduction (LLL) to recover the integer blocks from their decimal fractional parts of the square root.

## Concept

Recover each 12‑byte secret (i.e. 96‑bit integer) and reconstruct the flag. The provided solver uses lattice reduction (LLL) to recover the integer blocks from their decimal fractional parts of the square root.

## Objective

Recover each 12‑byte secret (i.e. 96‑bit integer) and reconstruct the flag. The provided solver uses lattice reduction (LLL) to recover the integer blocks from their decimal fractional parts of the square root.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Key observation
- Key observation (command 2)
- The solver (explained)
- Reproducing locally

## Tools

python, strings, file, pycryptodome, sage, fpylll

## Phases

### analysis: Key observation

Let s be a secret block (an integer). The code prints the fractional digits of sqrt(s) — call that fractional part β (a real number in [0,1)). Let a = floor(sqrt(s)) (the integer part). Then Rewriting: We can build a small lattice so that LLL returns a short vector revealing a and s. The solver constructs a basis matrix tuned to find integer relations between 1, 2, t and the scaled decimals; after LLL a short vector encodes a (called alpha in the code) and s can be recovered from it. Implementat

Documented artifact:
sqrt(s) = a + β
s = (a + β)^2 = a^2 + 2aβ + β^2.

**Expected:** returns a short vector revealing a and s.

### analysis: Key observation (command 2)

Let s be a secret block (an integer). The code prints the fractional digits of sqrt(s) — call that fractional part β (a real number in [0,1)). Let a = floor(sqrt(s)) (the integer part). Then Rewriting: We can build a small lattice so that LLL returns a short vector revealing a and s. The solver constructs a basis matrix tuned to find integer relations between 1, 2, t and the scaled decimals; after LLL a short vector encodes a (called alpha in the code) and s can be recovered from it. Implementat

Documented artifact:
mf * s = mf*a^2 + mf*(2 a β) + mf*(β^2).

**Expected:** returns a short vector revealing a and s.

### exploitation: The solver (explained)

We present the solver used, and then explain each step. Line‑by‑line (intuition) lb = len(str(beta)) — the printed digit string length; we use it to set mf = 10lb. beta = float(beta) / (10lb) — the fractional part as mp.mpf in (0,1). solve_matrix — construct a 3×4 integer matrix. Each row is a lattice basis vector. The 4th column holds the large integer approximations mf, mf*β, mf*β^2. The diagonal entries (1,2,t) are scaling choices that make the lattice favor short vectors corresponding to the

```python
from sage.all import matrix
import mpmath as mp
from Crypto.Util.number import long_to_bytes

mp.mp.prec = 3000
float = lambda x : mp.mpf(x)

with open('output.txt', 'r') as f :
    hints = eval(f.read())   # hints is a Python list of decimal strings (the outputs)

for beta in hints :
    lb = len(str(beta))                # number of decimal digits in the printed string
    beta = float(beta) / (10**lb)      # convert to mpf in (0,1)
    mult_factor = float(10**lb)        # mf = 10^L
    t = 2**48                          # scaling parameter for the lattice

    solve_matrix = matrix([
        (1, 0, 0, int(mult_factor)),
        (0, 2, 0, int(mult_factor * beta)),
        (0, 0, t, int(mult_factor * beta**2)),
    ])

    result_matrix = solve_matrix.LLL()
    result_row = result_matrix[0]
    alpha = result_row[1] // 4
    secret = <REDACTED_SECRET> - alpha**2)
    print(long_to_bytes(secret).decode(), end="")
print()
```

**Expected:** reveal 2a and a^2 - s up to simple algebraic operations.

### analysis: Reproducing locally

1. Put the challenge output.txt (the printed decimal strings produced by the original program) into the same folder as the solver. 2. Make sure you have SageMath (for matrix(...).LLL()), mpmath, and pycryptodome (for long_to_bytes) — or adapt the solver to use any LLL implementation that you have. Using sage command or sagecell is fine. 3. Run the solver:

**Expected:** sage -python solver.py

### analysis: Example run (expected output)

The original flag used in the challenge source was:

Documented artifact:
<REDACTED_FLAG>XXXX...

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Crismas-2025`
- Path: `Crypto/y33tflag/solver/writeup.md`
- Commit: `a059d2a6b10a7f3af450d8bf58046d2d5c3bb017`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Crismas-2025/blob/a059d2a6b10a7f3af450d8bf58046d2d5c3bb017/Crypto/y33tflag/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
