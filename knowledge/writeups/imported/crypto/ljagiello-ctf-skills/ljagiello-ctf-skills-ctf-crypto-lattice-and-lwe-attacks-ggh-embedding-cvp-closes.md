# CTF Crypto - Lattice and LWE Attacks - GGH Embedding / CVP Closest Vector (G2)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BD6223EE866C0EC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#ggh-embedding-cvp-closest-vector-g2
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

c = m * B_pub + e with small e (GGH cryptosystem) or LWE b = A*s + e.

## Concept

Apply the documented GGH Embedding / CVP Closest Vector (G2) technique when a challenge shows the same pattern.

## Objective

Apply the documented GGH Embedding / CVP Closest Vector (G2) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- c = m * B_pub + e with small e (GGH cryptosystem) or LWE b = A*s + e.
- GGH Embedding / CVP Closest Vector (G2)

## Tools

python, fpylll

## Phases

### analysis: Recognize GGH Embedding / CVP Closest Vector (G2)

c = m * B_pub + e with small e (GGH cryptosystem) or LWE b = A*s + e.

### exploitation: GGH Embedding / CVP Closest Vector (G2)

Apply the documented ggh embedding / cvp closest vector (g2) technique with challenge-specific parameters and inspect the result.

**Expected:** B_emb = [[ B_pub , 0 ],
         [  c    , λ ]]   # (n+1) x (m+1), λ in {1,2,4,...,128}

### analysis: GGH Embedding / CVP Closest Vector (G2) (implementation 2)

Apply the documented ggh embedding / cvp closest vector (g2) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL, CVP, GSO

def ggh_embed_lattice(B_pub, c, lam=1):
    n = len(B_pub)
    m = len(B_pub[0])
    rows = []
    for i in range(n):
        rows.append(list(B_pub[i]) + [0])
    rows.append(list(c) + [lam])
    return IntegerMatrix.from_matrix(rows)

def ggh_solve(B_pub, c):
    best = None
    best_err = None
    for lam in [1,2,4,8,16,32,64,128]:
        B = ggh_embed_lattice(B_pub, c, lam)
        LLL.reduction(B)
        # CVP vs Babai nuance:
        # CVP.closest_vector(B, target) is exact (exponential), use for dim<50;
        # else Babai nearest plane via GSO.Mat(B).babai(target) (approximate, fast).
        target = list(c) + [lam]
        try:
            # exact CVP when feasible; returns the lattice point directly
            cand = list(CVP.closest_vector(B, target))
        except Exception:
            # Babai nearest plane fallback: babai returns coefficient vector w,
            # so map it back to the lattice point with multiply_left.
            M = GSO.Mat(B)
            M.update_gso()
            w = M.babai(target)
            cand = list(B.multiply_left(w))
        # error-vector candidate: target minus lattice point, drop embed coord
        e_cand = [c[i] - cand[i] for i in range(len(c))]
        err = sum(v*v for v in e_cand)
        if best is None or err < best_err:
            best = cand
            best_err = err
    return best

# GSO.Mat.babai vs CVP.closest_vector:
# - CVP.closest_vector(B, target) exact, slow, dim<60
# - GSO.Mat(B).babai(target) approximate, fast, needs LLL/BKZ first
# Always LLL/BKZ before Babai; try CVP for toy CTF dims (<40).
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#ggh-embedding-cvp-closest-vector-g2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
