# Needle in a Multivariate Sekai

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D409F8ECD4328594`
> Repository: hax1ng/Sekai-CTF-2026
> Original path: crypto/needle-in-a-multivariate-sekai/README.md
> Source: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/needle-in-a-multivariate-sekai/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Sekai CTF 2026
**Difficulty:** 

## Description

The official challenge text was not recorded in our notes. What follows is reconstructed from the provided source and our solve. We are given a lattice-based signature scheme (challenge/sig.py, challenge/utils.py), a key generator (challenge/gen.py), the public key (challenge/pk.sobj), a transcript of 200 valid signatures (challenge/output.txt), and the verifier the remote runs (challenge/server.py): Verification is a single quadratic-form check. To get the flag we must submit an integer vector s ∈ ℤ^144 such that Call that 257-bit target t*: We do not need the secret key or a valid *scheme* signature — we only need one integer vector the public form maps to t*. This is an inhomogeneous quadratic-form representation problem in dimension 144.

## Concept

Reproduce the documented solution for Needle in a Multivariate Sekai and recover the flag.

## Objective

Reproduce the documented solution for Needle in a Multivariate Sekai and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/5 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Vulnerability / Core Concept (command 2)
- Vulnerability / Core Concept (command 3)

## Tools

netcat, python, sage, fpylll

## Phases

### analysis: Initial Analysis

The scheme. keygen() builds a structured, positive-definite quadratic form and hides it with a unimodular change of basis (U): Signing uses the trapdoor structure to construct x with x·M_secret·x == t, then publishes signature = U⁻¹ · x, so verification reduces to signature·M_public·signature == t. The p·I, q·I blocks plus the sum-of-four-squares trick (utils.four_squares) are what let the signer represent an arbitrary 257-bit t *integrally* with coefficient-1 directions — the public form has no

**Expected:** M_secret = block_matrix(ZZ, [
    [p, 0, M1.T],
    [0, q, M2.T],
    [M1, M2, M0],
])                      # p, q ≈ 2^80 prime;  M0 = M1 M1ᵀ/p + M2 M2ᵀ/q + small
M_public = U.T * M_secret * U

### analysis: Vulnerability / Core Concept

A general 144-dimensional quadratic form has O(n²) cross terms — that is what makes the representation problem hard. The exploit is to eliminate the cross terms entirely. If we can find public vectors v_0, …, v_{k-1} that are mutually orthogonal *under the public form* — i.e. — then any integer combination s = Σ c_i v_i diagonalizes: The scary 144-variable form collapses to a diagonal weighted sum of squares in as many variables as we have orthogonal vectors. Each d_i is an individual ~2^51–2^84

Documented artifact:
v_i · pk · v_j = 0     for all i ≠ j

### analysis: Vulnerability / Core Concept (command 2)

A general 144-dimensional quadratic form has O(n²) cross terms — that is what makes the representation problem hard. The exploit is to eliminate the cross terms entirely. If we can find public vectors v_0, …, v_{k-1} that are mutually orthogonal *under the public form* — i.e. — then any integer combination s = Σ c_i v_i diagonalizes: The scary 144-variable form collapses to a diagonal weighted sum of squares in as many variables as we have orthogonal vectors. Each d_i is an individual ~2^51–2^84

Documented artifact:
s · pk · s = Σ c_i²  d_i ,      where   d_i = v_i · pk · v_i .

### analysis: Vulnerability / Core Concept (command 3)

A general 144-dimensional quadratic form has O(n²) cross terms — that is what makes the representation problem hard. The exploit is to eliminate the cross terms entirely. If we can find public vectors v_0, …, v_{k-1} that are mutually orthogonal *under the public form* — i.e. — then any integer combination s = Σ c_i v_i diagonalizes: The scary 144-variable form collapses to a diagonal weighted sum of squares in as many variables as we have orthogonal vectors. Each d_i is an individual ~2^51–2^84

```bash
find integers c_i  with   Σ d_i c_i² = t* .
```

### analysis: 1. Build the pool of pk-orthogonal public vectors

A teammate first recovered 32 mutually pk-orthogonal short public vectors (solve/data/orthogonal_public_vecs_ext.pkl) together with a PARI-reduced penalty basis (solve/data/pari_reduced.pkl). We extend the pool with solve/continue_ortho.sage (SageMath, run on a compute host): the trick is to LLL-reduce a *penalized* Gram matrix that rewards being short under pk and orthogonal to everything already known: This grows the pool 32 → 34, saved as solve/data/orthogonal_public_vecs_ext_34.pkl. We verif

```python
A = Matrix([v * pk * T for v in known_orthogonal_vectors])   # pk-orthogonality residuals
C = G + (1  new v
# keep a row y iff  A*y == 0  (exactly pk-orthogonal)  and  y·G·y > 0
```

### exploitation: 2. Solve the diagonal equation `Σ d_i c_i² = t*`

solve/diag34_tools.py loads the 34 vectors, computes D = [d_0 … d_33] and t*, and exposes Q(c) = Σ d_i c_i². solve/subdiag_solver.py then: 1. Greedily consumes t* with the 10 largest weights (indices 24–33), leaving a ~68-bit residual over the low-24 weights: remaining low target = 171437550848349330164 (68 bits) 2. Exactly solves the low-24 residual. Because signs don't matter, it searches nonnegative magnitudes with a pair-move + Babai (CVP) descent restarted over several seeds until the resid

```python
c = [58, 24, 84,  4, 35, 13,  9, 16,
     10,  3, 13, 11,  5,  1,  1,  0,
      1,  1,  0,  0,  0,  0,  0,  0,
      1,  1,  0,  1,  2, 309, 7683661, 4781,
     31440433842857,
     105678508737623282040670280]
```

### analysis: 3. Assemble the signature and submit

solve/assemble.py rebuilds s = Σ c_i v_i, checks the diagonal identity and the real verifier equation, and writes solution.json / solution.txt: Running it reproduces the exact answer: solve/submit.py re-verifies s · pk · s == t* locally (refusing to send otherwise) and pipes the vector to the remote:

```python
sig = [0] * 144
for ci, vi in zip(c, V):          # V = the 34 pk-orthogonal vectors
    for j in range(144):
        sig[j] += ci * vi[j]
assert qform(pk, sig) == t*        # sig · pk · sig == t*
```

**Expected:** { cat solution.txt; printf '\n'; } | nc :1337
# Signature: <REDACTED_FLAG>

### analysis: 3. Assemble the signature and submit (command 2)

solve/assemble.py rebuilds s = Σ c_i v_i, checks the diagonal identity and the real verifier equation, and writes solution.json / solution.txt: Running it reproduces the exact answer: solve/submit.py re-verifies s · pk · s == t* locally (refusing to send otherwise) and pipes the vector to the remote:

```bash
python3 assemble.py
sum d_i c_i^2 == t* : True
re-derived sig == stored sig : True
sig^T pk sig == t* : True
wrote solution.json / solution.txt
```

**Expected:** { cat solution.txt; printf '\n'; } | nc :1337
# Signature: <REDACTED_FLAG>

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

### analysis: Repository layout

Note: the SageMath step (continue_ortho.sage) and the exact search (subdiag_solver.py) were run on a separate compute host with SageMath/fpylll. The recovered artifacts in solve/data/ let assemble.py reproduce the exact solution.json offline in a couple of seconds.

Documented artifact:
challenge/                         # unmodified challenge distribution
  sig.py  utils.py  server.py  gen.py
  pk.sobj                          # public key (zlib+pickle, base-32 dense matrix)
  output.txt                       # 200 sample signatures
solve/
  loader.py                        # Sage-free pk.sobj parser + qform/target helpers
  continue_ortho.sage              # extends the pk-orthogonal vector pool 32 -> 34 (SageMath)
  diag34_tools.py                  # loads the 34 vectors, D = [d_i], t*, Q(c)
  subdiag_solver.py                # greedy-high + exact low-24 diagonal solve -> coeff pkl
  assemble.py                      # rebuild sig from coeffs, verify, write solution.json/.txt
  submit.py                        # local re-check + send to remote
  data/
    orthogonal_public_vecs_ext.pkl       # 32-vector starting stash
    orthogonal_public_vecs_ext_34.pkl    # final 34 pk-orthogonal vectors
    pari_reduced.pkl                     # PARI-reduced penalty basis for continue_ortho
    diag34_coeff_solution.pkl            # (c[34], sig[144]) recovered answer
solution.json / solution.txt       # final 144-dim signature accepted by the server

## Lessons Learned

- Diagonalize the form, don't fight it. A 144-variable quadratic-form representation
- Finding the orthogonal frame is a lattice problem. Penalizing a Gram matrix by
- Weighted-square Diophantine solving: greedily consume the target with the largest
- You often don't need the trapdoor. Verification only checks one quadratic value, so a

## Source

- Repository: `hax1ng/Sekai-CTF-2026`
- Path: `crypto/needle-in-a-multivariate-sekai/README.md`
- Commit: `d9eb9564e1d098e3a45fd91d3ca91440300b73c6`
- URL: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/needle-in-a-multivariate-sekai/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
