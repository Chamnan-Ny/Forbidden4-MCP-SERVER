# NacreVault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4F26014F5D3EBF2`
> Repository: hax1ng/compfest-ctf-2026
> Original path: crypto/nacrevault/README.md
> Source: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/crypto/nacrevault/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Unknown
**Difficulty:** 

## Description

A ternary state was used to seal the vault. Recover it from the attached transcript. Flag format:  We're handed transcript.json and sample.hex. No server, no oracle — pure offline cryptanalysis.

## Concept

Reproduce the documented solution for NacreVault and recover the flag.

## Objective

Reproduce the documented solution for NacreVault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Step 1: The polynomial modulus factors
- Step 2: Compressing 192 coefficients into 64
- Step 2: Compressing 192 coefficients into 64 (command 2)

## Tools

python, file, fpylll

## Phases

### analysis: Initial Analysis

The challenge file is chall.py. Reading it tells us the full picture: The hidden state is a vector s of length 192 where every entry is in {-1, 0, 1} — that's what "ternary" means. The challenge calls it a trit (ternary digit), analogous to a bit in binary. Two pieces of information are given in the transcript: 1. A noisy polynomial product. The ring element a is derived deterministically from a public seed, then the challenger computes B = a * s + error inside the polynomial ring Z_Q[x] / (x^19

Documented artifact:
N = 192   # secret length (number of trits)
P = 17    # small modulus for side equations
Q = 4093  # large modulus for the noisy polynomial sample
E = 35    # error bound

### analysis: Step 1: The polynomial modulus factors

The ring modulus is x^192 + 1. This is not irreducible — it factors over the integers as: The factor x^64 + 1 is the useful one. Any computation done in Z_Q[x] / (x^192 + 1) can be projected down into the smaller ring Z_Q[x] / (x^64 + 1) by reducing modulo x^64 + 1. Ring homomorphisms preserve addition and multiplication, so the equation stays valid after projection.

Documented artifact:
x^192 + 1 = (x^64 + 1)(x^128 - x^64 + 1)

### analysis: Step 2: Compressing 192 coefficients into 64

Write the secret polynomial with its three 64-coefficient blocks: In Z_Q[x] / (x^64 + 1), we have x^64 = -1 and therefore x^128 = 1. Reducing mod x^64 + 1: Coefficient by coefficient, for 0 <= i < 64: Each of the three s values is ternary, so t_i is an integer in [-3, 3]. That's a small range. The projected 192-dim noisy equation becomes a 64-dim noisy equation: where a' and B' are the same projection of a and B, and the projected error satisfies |e'_i| <= 3 * 35 = 105. We just turned a 192-dime

Documented artifact:
s(x) = s0(x) + x^64 * s1(x) + x^128 * s2(x)

### analysis: Step 2: Compressing 192 coefficients into 64 (command 2)

Write the secret polynomial with its three 64-coefficient blocks: In Z_Q[x] / (x^64 + 1), we have x^64 = -1 and therefore x^128 = 1. Reducing mod x^64 + 1: Coefficient by coefficient, for 0 <= i < 64: Each of the three s values is ternary, so t_i is an integer in [-3, 3]. That's a small range. The projected 192-dim noisy equation becomes a 64-dim noisy equation: where a' and B' are the same projection of a and B, and the projected error satisfies |e'_i| <= 3 * 35 = 105. We just turned a 192-dime

Documented artifact:
t(x) = s0(x) - s1(x) + s2(x)

### analysis: Step 2: Compressing 192 coefficients into 64 (command 3)

Write the secret polynomial with its three 64-coefficient blocks: In Z_Q[x] / (x^64 + 1), we have x^64 = -1 and therefore x^128 = 1. Reducing mod x^64 + 1: Coefficient by coefficient, for 0  +

### exploitation: Step 3: Lattice attack — Kannan embedding

We need to find a short integer vector t such that: where A' is the 64×64 negacyclic multiplication matrix of a' in Z_Q[x] / (x^64 + 1), and the residual must be small (bounded by 105). This is a Closest Vector Problem (CVP) instance — find the lattice vector A' * t (mod Q) closest to B'. We convert it to a Shortest Vector Problem (SVP) via the Kannan embedding: add a row for the target B' and augment the lattice so the planted short vector encodes both the solution and the error. The embedding

**Expected:** A' * t ≡ B' (mod Q)
...
[ Q * I_64    0          0  ]   <- q-multiples cancel unwanted a'*t components
[ A'          W * I_64   0  ]   <- selecting column j adds a'_j to error, W*e_j to secret
[ -B'         0          T  ]   <- the affine shift; our target row
...
(A'*t - B' mod Q,   W*t,   T)

### analysis: Phase 1: Build the lattice basis

solve_lattice.py handles all of this. Generate the fplll-format basis: This writes a (2*192 + 48 + 1) x (2*192 + 48 + 1) = 433-dimensional basis covering the full problem (errors, secret, and the mod-17 equations all in one embedding). Alternatively, the kernel-eliminated variant is smaller: The kernel mode uses RREF to eliminate the 48 mod-17 equations exactly beforehand, producing a smaller basis. The primary solve used the projected ring variant described in the writeup (64+64+1 = 129 dimensi

```bash
python3 solve_lattice.py gen basis.txt --W 25 --T 1
```

### analysis: Phase 1: Build the lattice basis (command 2)

solve_lattice.py handles all of this. Generate the fplll-format basis: This writes a (2*192 + 48 + 1) x (2*192 + 48 + 1) = 433-dimensional basis covering the full problem (errors, secret, and the mod-17 equations all in one embedding). Alternatively, the kernel-eliminated variant is smaller: The kernel mode uses RREF to eliminate the 48 mod-17 equations exactly beforehand, producing a smaller basis. The primary solve used the projected ring variant described in the writeup (64+64+1 = 129 dimensi

```bash
python3 solve_lattice.py gen-kernel basis_kernel.txt --W 25 --T 1
```

### analysis: Phase 1: Build the lattice basis (command 3)

solve_lattice.py handles all of this. Generate the fplll-format basis: This writes a (2*192 + 48 + 1) x (2*192 + 48 + 1) = 433-dimensional basis covering the full problem (errors, secret, and the mod-17 equations all in one embedding). Alternatively, the kernel-eliminated variant is smaller: The kernel mode uses RREF to eliminate the 48 mod-17 equations exactly beforehand, producing a smaller basis. The primary solve used the projected ring variant described in the writeup (64+64+1 = 129 dimensi

```python
def coeff_matrix(n, a):
    return [[a[(i-j) % n] if i-j >= 0 else -a[(i-j) % n]
             for j in range(n)] for i in range(n)]
```

### analysis: Phase 2: Reduce with LLL, BKZ, then G6K

Run fplll on the generated basis: Then run the G6K sieve (requires the g6k Python package, best done on a machine with plenty of RAM): workout progressively increases the sieving dimension until the shortest vector meets the goal_r0 Gram-Schmidt norm bound. When it does, the planted short vector — encoding our projected secret — is in the reduced basis.

```bash
fplll -a lll basis.txt > reduced_lll.txt
fplll -a bkz -b 30 reduced_lll.txt > reduced_bkz.txt
```

### analysis: Phase 2: Reduce with LLL, BKZ, then G6K (command 2)

Run fplll on the generated basis: Then run the G6K sieve (requires the g6k Python package, best done on a machine with plenty of RAM): workout progressively increases the sieving dimension until the shortest vector meets the goal_r0 Gram-Schmidt norm bound. When it does, the planted short vector — encoding our projected secret — is in the reduced basis.

```python
from fpylll import IntegerMatrix, LLL, BKZ
from g6k import Siever
from g6k.algorithms.workout import workout
from fpylll.tools.bkz_stats import dummy_tracer

basis = IntegerMatrix.from_file("basis_kernel.txt")
LLL.reduction(basis)
BKZ.reduction(basis, BKZ.Param(block_size=30, max_loops=8, flags=BKZ.AUTO_ABORT))

g6k = Siever(basis)
workout(
    g6k, dummy_tracer, 0, basis.nrows,
    dim4free_min=30, dim4free_dec=2,
    start_n=50, goal_r0=300000, verbose=True,
    pump_params={"down_sieve": False, "saturation_error": "weaken"},
)
```

### exploitation: Phase 3: Scan the reduced basis for the solution

The scan function looks for rows where: The last entry is ±T (the affine marker) The mod-17 block (entries 2n through 2n+m) is all zero The secret block (entries n through 2n) is divisible by W If a row passes all three checks, extract s = [row[n+j] // W for j in range(n)] and call verify_and_flag(). For the kernel variant:

```bash
python3 solve_lattice.py scan reduced_bkz.txt --W 25 --T 1
```

## Lessons Learned

- The ring factorization is the heart of this challenge.
- x^192 + 1 splits as (x^64 + 1)(x^128 - x^64 + 1), letting us project a 192-dimensional problem down to 64 dimensions.
- This is not a fluke — in real lattice cryptography, choosing ring degrees that factor is a known weakness, and security proofs for Ring-LWE often require the modulus polynomial to be irreducible (or at least prime-power cyclotomic).
- Kannan embedding converts CVP to SVP.
- Whenever you see "find a short secret satisfying a noisy linear equation mod q", think lattice attack.
- The Kannan embedding appends the target as an affine row and the planted solution becomes the shortest vector in the augmented lattice.

## Source

- Repository: `hax1ng/compfest-ctf-2026`
- Path: `crypto/nacrevault/README.md`
- Commit: `aa0743c843bd72a77c79b2bfd77c1d32521d75bb`
- URL: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/crypto/nacrevault/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
