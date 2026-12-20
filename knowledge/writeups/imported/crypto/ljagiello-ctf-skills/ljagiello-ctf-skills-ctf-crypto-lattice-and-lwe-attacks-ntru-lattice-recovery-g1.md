# CTF Crypto - Lattice and LWE Attacks - NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79BB662FB87B38EF`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#ntru-lattice-recovery-g1----ntru-ntru-prime-kyber-flattening
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

h = g * f^{-1} mod q with small f,g (coeffs in {-1,0,1} or narrow Gaussian). CTF gives h and q, sometimes N.

## Concept

Apply the documented NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening technique when a challenge shows the same pattern.

## Objective

Apply the documented NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- h = g * f^{-1} mod q with small f,g (coeffs in {-1,0,1} or narrow Gaussian). CTF gives h and q, sometimes N.
- NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening

## Tools

python, fpylll

## Phases

### analysis: Recognize NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening

h = g * f^{-1} mod q with small f,g (coeffs in {-1,0,1} or narrow Gaussian). CTF gives h and q, sometimes N.

### exploitation: NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening

Apply the documented ntru lattice recovery (g1) -- ntru / ntru prime / kyber flattening technique with challenge-specific parameters and inspect the result.

**Expected:** B = [[ q*I_N ,  0  ],
     [  H    , I_N ]]   # 2N x 2N, row convention as fpylll

### analysis: NTRU Lattice Recovery (G1) -- NTRU / NTRU Prime / Kyber Flattening (implementation 2)

Apply the documented ntru lattice recovery (g1) -- ntru / ntru prime / kyber flattening technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL, BKZ

def ntru_lattice(h, q, negacyclic=True):
    """Build NTRU lattice B=[[qI 0],[H I]] for ring x^N +/-1."""
    N = len(h)
    # H negacyclic vs circulant
    def rot(row, k):
        # k-th row of H: h shifted by k, sign flip for x^N+1 wrap
        r = [0]*N
        for j in range(N):
            idx = (j - k) % N
            s = -1 if (negacyclic and j < k) else 1
            r[j] = (s * h[idx]) % q
        return r
    n = 2*N
    rows = [[0]*n for _ in range(n)]
    for i in range(N):
        rows[i][i] = q
    for i in range(N):
        r = rot(h, i)
        for j in range(N):
            rows[N+i][j] = r[j]  # H block
        rows[N+i][N+i] = 1       # I block
    return IntegerMatrix.from_matrix(rows)

def recover_ntru(h, q, negacyclic=True):
    B = ntru_lattice(h, q, negacyclic)
    LLL.reduction(B)
    # BKZ for tighter instances (Kyber k=2 dim 512 needs BKZ 25+)
    try:
        BKZ.reduction(B, BKZ.Param(block_size=25))
    except Exception:
        pass
    # scan short rows for small (f,g)
    cand = []
    for i in range(B.nrows):
        row = [int(B[i,j]) for j in range(B.ncols)]
        # center g part is row[0:N] ? Actually last N is f, first N is g? Check convention
        # Our rows: top half is (q*e_i,0), bottom half is (H row, e_i)
        # Short vector (g, f) has g = H*f mod q centered
        # Test norm small and coeffs in [-q/2,q/2]
        if all(-5 <= v <= 5 for v in row):  # toy bound; tune for real q
            cand.append(row)
    return B, cand

# center: g = (h * f) mod q mapped to [-q/2,q/2]
def center_mod(v, q):
    return [(x + q//2) % q - q//2 for x in v]

# distinguish ring: x^N+1 vs x^N-1 vs x^p-x-1 vs x^256+1
# NTRU Prime p primes 653/761/857, x^p-x-1 not cyclotomic -- lattice same shape but H is circulant with different modulus.
# Kyber flattening: Module-LWE rank k=2/3/4, N=256, q=3329 -- flatten each polynomial coeff vector length 256*k (see ML-KEM section).
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#ntru-lattice-recovery-g1----ntru-ntru-prime-kyber-flattening

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
