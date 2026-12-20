# CTF Crypto - Lattice and LWE Attacks - Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C536C6886A4C9B69`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#subset-sum-knapsack-via-lattice-reduction-hitcon-ctf-2017-backdoorctf-2023
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

recover a binary vector x_i ∈ {0,1} such that:

## Concept

Apply the documented Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023) technique when a challenge shows the same pattern.

## Objective

Apply the documented Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- recover a binary vector x_i ∈ {0,1} such that:
- Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023)

## Tools

python, sage, fpylll

## Phases

### analysis: Recognize Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023)

recover a binary vector x_i ∈ {0,1} such that:

### exploitation: Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023)

Apply the documented subset sum / knapsack via lattice reduction (hitcon ctf 2017, backdoorctf 2023) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix

def knapsack_lattice(weights, target):
    n = len(weights)
    rows = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        rows[i][i] = 1
        rows[i][n] = int(weights[i])
    rows[n][n] = int(-target)
    return IntegerMatrix.from_matrix(rows)
```

### analysis: Subset Sum / Knapsack via Lattice Reduction (HITCON CTF 2017, BackdoorCTF 2023) (implementation 2)

Apply the documented subset sum / knapsack via lattice reduction (hitcon ctf 2017, backdoorctf 2023) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import Matrix, ZZ

def knapsack_lattice(weights, target):
    n = len(weights)
    M = Matrix(ZZ, n + 1, n + 1)
    for i in range(n):
        M[i, i] = 1
        M[i, n] = weights[i]
    M[n, n] = -target
    return M
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#subset-sum-knapsack-via-lattice-reduction-hitcon-ctf-2017-backdoorctf-2023

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
