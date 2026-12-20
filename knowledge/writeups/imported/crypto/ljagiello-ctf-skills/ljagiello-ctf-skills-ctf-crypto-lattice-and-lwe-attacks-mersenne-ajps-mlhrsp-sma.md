# CTF Crypto - Lattice and LWE Attacks - Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC814D06162631C5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/lattice-and-lwe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#mersenne-ajps-mlhrsp-small-roots-g3----p-2n--1
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

h = f/g mod p with p = 2^n -1 Mersenne prime, n=11213, w=10 (L3ak / Mayhem CTF 2024) or n=521,127,607 toy. f,g small weight w (sparse 0/1, w=10 ones).

## Concept

Apply the documented Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1 technique when a challenge shows the same pattern.

## Objective

Apply the documented Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- h = f/g mod p with p = 2^n -1 Mersenne prime, n=11213, w=10 (L3ak / Mayhem CTF 2024) or n=521,127,607 toy. f,g small weight w (sparse 0/1, w=10 ones).
- Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1

## Tools

python, fpylll

## Phases

### analysis: Recognize Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1

h = f/g mod p with p = 2^n -1 Mersenne prime, n=11213, w=10 (L3ak / Mayhem CTF 2024) or n=521,127,607 toy. f,g small weight w (sparse 0/1, w=10 ones).

### exploitation: Mersenne AJPS / MLHRSP Small Roots (G3) -- p = 2^n -1

Apply the documented mersenne ajps / mlhrsp small roots (g3) -- p = 2^n -1 technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL

def mersenne_ajps_lattice(h, p, n, w, s=5):
    """Mersenne AJPS lattice p=2^n-1, h=f/g mod p, weight w.
    Builds 6x6 shifts (s=5, i/j loops) scaled X=2^{xi1 n} Y=2^{xi2 n}.
    Toy demo: n=521 w=4, 6x6 lattice finds small f,g.
    """
    # exponents xi1, xi2 from ePrint 2024/2080 Table 1 (depends on w/n ratio)
    # For w=10, n=11213: xi1~0.14, xi2~0.14 (both ~ w/n log)
    xi1, xi2 = 0.14, 0.14
    X = 1 = 36:
                    break
                # poly = x^i y^j F^k p^{s-k}
                # encode as bivariate; flatten to 1D by Kronecker (deg bounds)
                # For demo, flatten as [coeff for x^a y^b] with a,b  ground_roots
    # then check h*g - f == 0 mod p and Hamming weight w
    return None  # skeleton -- fill F^k expansion via Kronecker substitution y -> x^{D}

# Mersenne AJPS -- use X=2^{xi1 n} Y=2^{xi2 n} scaling, LLL on 6x6 (s=5)
# If weight larger (w=10), lattice needs larger X/Y and BKZ block 20+.
# Verify: h*g mod p == f and popcount(f)==popcount(g)==w
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/lattice-and-lwe.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/lattice-and-lwe.md#mersenne-ajps-mlhrsp-small-roots-g3----p-2n--1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
