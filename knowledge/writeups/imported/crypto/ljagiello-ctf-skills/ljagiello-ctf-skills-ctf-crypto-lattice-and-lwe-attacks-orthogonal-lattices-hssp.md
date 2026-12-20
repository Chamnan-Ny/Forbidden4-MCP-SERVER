# CTF Crypto - Lattice and LWE Attacks - Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE85011F5E2E2CE9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#orthogonal-lattices-hssp-ahssp-style-recovery-zer0pts-ctf-2022
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

you do not directly know the secret matrix or subset, but you can construct vectors that should be orthogonal to it modulo M or p.

## Concept

Apply the documented Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022) technique when a challenge shows the same pattern.

## Objective

Apply the documented Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- you do not directly know the secret matrix or subset, but you can construct vectors that should be orthogonal to it modulo M or p.
- Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022)

## Tools

python, sage, fpylll

## Phases

### analysis: Recognize Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022)

you do not directly know the secret matrix or subset, but you can construct vectors that should be orthogonal to it modulo M or p.

### exploitation: Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022)

Apply the documented orthogonal lattices: hssp / ahssp style recovery (zer0pts ctf 2022) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL

def orthogonal_lattice_recovery(H, M):
    """Recover hidden binary basis from h = alpha * A (mod M).

    H: observed matrix (k x n) over Z_M as list-of-lists or IntegerMatrix
    M: modulus
    Returns: LLL-reduced orthogonal lattice whose kernel reveals A.
    """
    if hasattr(H, "nrows"):
        k, n = H.nrows, H.ncols
        H_list = [[int(H[i, j] % M) for j in range(n)] for i in range(k)]
    else:
        H_list = H
        k, n = len(H_list), len(H_list[0]) if H_list else (0, 0)
    dim = k + n
    rows = [[0] * dim for _ in range(dim)]
    for i in range(k):
        rows[i][i] = M
    for j in range(n):
        for i in range(k):
            rows[k + j][i] = int(H_list[i][j] % M)
        rows[k + j][k + j] = 1
    L = IntegerMatrix.from_matrix(rows)
    LLL.reduction(L)
    # Short rows in the bottom-right block are orthogonal to the hidden basis
    return L
```

### analysis: Orthogonal Lattices: HSSP / AHSSP Style Recovery (zer0pts CTF 2022) (implementation 2)

Apply the documented orthogonal lattices: hssp / ahssp style recovery (zer0pts ctf 2022) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import Matrix, ZZ, identity_matrix, block_matrix

def orthogonal_lattice_recovery(H, M):
    """Recover hidden binary basis from h = alpha * A (mod M).

    H: observed matrix (k x n) over Z_M
    M: modulus
    Returns: LLL-reduced orthogonal lattice whose kernel reveals A.
    """
    k, n = H.nrows(), H.ncols()
    # Build lattice: [M*I_k | 0; H^T | I_n]
    top = block_matrix([[M * identity_matrix(k), Matrix(ZZ, k, n)]])
    bot = block_matrix([[H.change_ring(ZZ).transpose(), identity_matrix(n)]])
    L = block_matrix([[top], [bot]])
    L_reduced = L.LLL()
    # Short rows in the bottom-right block are orthogonal to the hidden basis
    return L_reduced
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#orthogonal-lattices-hssp-ahssp-style-recovery-zer0pts-ctf-2022

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
