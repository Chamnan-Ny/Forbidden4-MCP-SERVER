# CTF Crypto - Lattice and LWE Attacks - BDD Predicate / LadderLeak -- Below HNP (G6/G17)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32460C12034DBA97`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#bdd-predicate-ladderleak----below-hnp-g6g17
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

under HNP: ECDSA with >100 signatures leaking only 1-4 bits of nonce k (top bits, low bits, or predicate k 100 sigs 1-4 bits then BKZ 25+ recovers d (private key) with high probability. LadderLeak <1bit: ECDSA k from LadderLeak / Montgomery ladder leaks predicate k < q/2 or k's MSB predicate via side-channel -- less than 1 bit per sig. Attack via predicate enumeration + BDD lattice (Fries et al.):

## Concept

Apply the documented BDD Predicate / LadderLeak -- Below HNP (G6/G17) technique when a challenge shows the same pattern.

## Objective

Apply the documented BDD Predicate / LadderLeak -- Below HNP (G6/G17) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- under HNP: ECDSA with >100 signatures leaking only 1-4 bits of nonce k (top bits, low bits, or predicate k 100 sigs 1-4 bits then BKZ 25+ recovers d (private key) with high probabi
- BDD Predicate / LadderLeak -- Below HNP (G6/G17)

## Tools

python, fpylll

## Phases

### analysis: Recognize BDD Predicate / LadderLeak -- Below HNP (G6/G17)

under HNP: ECDSA with >100 signatures leaking only 1-4 bits of nonce k (top bits, low bits, or predicate k 100 sigs 1-4 bits then BKZ 25+ recovers d (private key) with high probability. LadderLeak <1bit: ECDSA k from LadderLeak / Montgomery ladder leaks predicate k < q/2 or k's MSB predicate via side-channel -- less than 1 bit per sig. Attack via predicate enumeration + BDD lattice (Fries et al.):

### exploitation: BDD Predicate / LadderLeak -- Below HNP (G6/G17)

Apply the documented bdd predicate / ladderleak -- below hnp (g6/g17) technique with challenge-specific parameters and inspect the result.

```python
# LadderLeak: predicate P(k) = 1 if k < q/2 else 0  (<1 bit)
# Collect N=200..500 sigs, build predicate lattice, enumerate 2^{t} possibilities for first t predicates
# For each guess, run BDD lattice and test d candidate via ecdsa verify
# Library: https://github.com/malb/bdd-predicate  (ecdsa_hnp.py)
# Usage: python ecdsa_hnp.py --sigs sigs.txt --bits 1 --predicate ladder
```

### analysis: BDD Predicate / LadderLeak -- Below HNP (G6/G17) (implementation 2)

Apply the documented bdd predicate / ladderleak -- below hnp (g6/g17) technique with challenge-specific parameters and inspect the result.

```python
# BDD predicate sketch (>100 sigs 1-4 bits)
from fpylll import IntegerMatrix, LLL, GSO
def bdd_predicate_lattice(sigs, q, bits_leaked=1):
    """sigs: list of (r,s,hash, leaked_high_bits) etc. Build HNP BDD lattice."""
    n = len(sigs)
    # lattice: q*I | 0 ;  a_i | bound/q  ;  b_i | 0
    # a_i = r_i * s_i^{-1} mod q, b_i = hash * s_i^{-1} mod q
    # See HNP section for full build; here add predicate scaling for 1-4 bits
    rows = [[0]*(n+2) for _ in range(n+2)]
    # ... fill ...
    M = IntegerMatrix.from_matrix(rows)
    LLL.reduction(M)
    # CVP via Babai
    gso = GSO.Mat(M)
    gso.update_gso()
    target = [0]*(n+2)  # predicate target vector
    # ... set target from leaked bits ...
    cand = gso.babai(target)
    return cand
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#bdd-predicate-ladderleak----below-hnp-g6g17

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
