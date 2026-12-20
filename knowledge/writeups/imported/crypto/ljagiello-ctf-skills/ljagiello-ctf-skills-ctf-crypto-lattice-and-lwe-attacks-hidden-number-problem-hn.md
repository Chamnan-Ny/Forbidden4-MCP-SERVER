# CTF Crypto - Lattice and LWE Attacks - Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFCD35C25BAF3B88`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#hidden-number-problem-hnp-partial-nonce-biased-nonce-nullcon-hackim-2020-ledger-donjon-ctf-2020
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

signatures or RNG equations leak a few bits of a hidden value k, or k is sampled from a small / biased range.

## Concept

Apply the documented Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- signatures or RNG equations leak a few bits of a hidden value k, or k is sampled from a small / biased range.
- Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020)

## Tools

python, sage, fpylll

## Phases

### analysis: Recognize Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020)

signatures or RNG equations leak a few bits of a hidden value k, or k is sampled from a small / biased range.

### exploitation: Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020)

Apply the documented hidden number problem (hnp): partial nonce / biased nonce (nullcon hackim 2020, ledger donjon ctf 2020) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix

def build_hnp_lattice(q, coeffs, bounds):
    n = len(coeffs)
    rows = []
    for i in range(n):
        row = [0] * (n + 1)
        row[i] = q
        rows.append(row)

    last = [c for c in coeffs] + [bounds]
    rows.append(last)
    return IntegerMatrix.from_matrix(rows)
```

### analysis: Hidden Number Problem (HNP): Partial Nonce / Biased Nonce (nullcon HackIM 2020, Ledger Donjon CTF 2020) (implementation 2)

Apply the documented hidden number problem (hnp): partial nonce / biased nonce (nullcon hackim 2020, ledger donjon ctf 2020) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import Matrix, ZZ

def build_hnp_lattice(q, coeffs, bounds):
    n = len(coeffs)
    rows = []
    for i in range(n):
        row = [0] * (n + 1)
        row[i] = q
        rows.append(row)

    last = [c for c in coeffs] + [bounds]
    rows.append(last)
    return Matrix(ZZ, rows)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#hidden-number-problem-hnp-partial-nonce-biased-nonce-nullcon-hackim-2020-ledger-donjon-ctf-2020

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
