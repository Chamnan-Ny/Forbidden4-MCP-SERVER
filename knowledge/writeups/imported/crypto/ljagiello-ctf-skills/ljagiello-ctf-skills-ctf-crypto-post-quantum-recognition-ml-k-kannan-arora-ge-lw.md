# CTF Crypto - Post-Quantum Recognition (ML-KEM / ML-DSA / Estimator) - Kannan / Arora-Ge / LWE Estimator Decision Tree (G10)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68DD8795FFDAB6B3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/post-quantum.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/post-quantum.md#kannan-arora-ge-lwe-estimator-decision-tree-g10
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When to use what:

## Concept

Apply the documented Kannan / Arora-Ge / LWE Estimator Decision Tree (G10) technique when a challenge shows the same pattern.

## Objective

Apply the documented Kannan / Arora-Ge / LWE Estimator Decision Tree (G10) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When to use what:
- Kannan / Arora-Ge / LWE Estimator Decision Tree (G10)

## Tools

python

## Phases

### analysis: Recognize Kannan / Arora-Ge / LWE Estimator Decision Tree (G10)

When to use what:

### exploitation: Kannan / Arora-Ge / LWE Estimator Decision Tree (G10)

Apply the documented kannan / arora-ge / lwe estimator decision tree (g10) technique with challenge-specific parameters and inspect the result.

```python
# estimator decision sketch (run offline: python -m estimator ...)
# Input: n=512, q=3329, Xs=CBeta(eta=2), Xe=CBeta(eta=2), m=256k
# Output: cost of BKZ 40 vs Arora-Ge vs hybrid
# In CTF, estimate with: from estimator import LWE
# LWE.estimate(n, q, Xs, Xe, m)
```

### analysis: Kannan / Arora-Ge / LWE Estimator Decision Tree (G10) (implementation 2)

Apply the documented kannan / arora-ge / lwe estimator decision tree (g10) technique with challenge-specific parameters and inspect the result.

Documented artifact:
LWE instance (n,q,m,Xs,Xe)
 ├─ B  2n  --> Arora-Ge (linearize, Gröbner)
 ├─ secret sparse (h  hybrid MITM + BKZ
 ├─ dim  Kannan embedding + LLL then CVP.closest_vector
 ├─ dim 80-150 --> Bai-Galbraith embedding + BKZ 20-30 + GSO.Mat.babai
 └─ dim >150  --> estimator + BKZ 40+ or flatter (dim>100)

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/post-quantum.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/post-quantum.md#kannan-arora-ge-lwe-estimator-decision-tree-g10

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
