# CTF Crypto - Advanced Mathematical Attacks - Elliptic Curve Isogenies

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FD2E7E4FBBDAC43`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#elliptic-curve-isogenies
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

guess one 3-isogeny step, build auxiliary isogeny γ: E0 → X0 from known endomorphism ring of E0: y^2 = x^3 + 6x^2 + x ((2i)^2 = [-4]), form X0 × E_B → Jac(H) (genus-2), apply Richelot (2,2)-chain; splits iff guess correct -- oracle recovers ternary secret digits iteratively.

## Concept

Apply the documented Elliptic Curve Isogenies technique when a challenge shows the same pattern.

## Objective

Apply the documented Elliptic Curve Isogenies technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- guess one 3-isogeny step, build auxiliary isogeny γ: E0 → X0 from known endomorphism ring of E0: y^2 = x^3 + 6x^2 + x ((2i)^2 = [-4]), form X0 × E_B → Jac(H) (genus-2), apply Riche
- Elliptic Curve Isogenies

## Tools

python, sage

## Phases

### analysis: Recognize Elliptic Curve Isogenies

guess one 3-isogeny step, build auxiliary isogeny γ: E0 → X0 from known endomorphism ring of E0: y^2 = x^3 + 6x^2 + x ((2i)^2 = [-4]), form X0 × E_B → Jac(H) (genus-2), apply Richelot (2,2)-chain; splits iff guess correct -- oracle recovers ternary secret digits iteratively.

### exploitation: Elliptic Curve Isogenies

Apply the documented elliptic curve isogenies technique with challenge-specific parameters and inspect the result.

```python
# Height estimation via random walks to leaves
def estimate_height(j, neighbors_func, trials=100):
    min_depth = float('inf')
    for _ in range(trials):
        depth, curr = 0, j
        while True:
            nbrs = neighbors_func(curr)
            if len(nbrs) <= 1:  # leaf node
                break
            curr = random.choice(nbrs)
            depth += 1
        min_depth = min(min_depth, depth)
    return min_depth

# Find path between two nodes via LCA
def find_path(start, end):
    # Ascend from both nodes tracking heights
    # Find least common ancestor
    # Concatenate: path_up(start) + reversed(path_up(end))
    pass
```

### analysis: Elliptic Curve Isogenies (implementation 2)

Apply the documented elliptic curve isogenies technique with challenge-specific parameters and inspect the result.

```python
# Detection: SIDH vs generic isogeny
def is_sidh_params(p):
    # p = 2^a * 3^b * f ± 1  (SIKEp434: 2^216*3^137-1)
    tmp = p + 1 if p % 2 == 1 else p - 1  # try ±1
    # strip powers of 2 and 3
    for pr in (2, 3):
        while tmp % pr == 0:
            tmp //= pr
    return tmp < 1000  # small cofactor f
# If is_sidh_params(p) and challenge publishes torsion images, STOP: run Castryck-Decru, not Φ2 walk.
```

### analysis: Elliptic Curve Isogenies (implementation 3)

Apply the documented elliptic curve isogenies technique with challenge-specific parameters and inspect the result.

```python
# Sage reference: castryck_decru_shortcut.sage (Wouter Castryck & Thomas Decru)
# https://github.com/WouterCastryck/Castryck-Decru-SageMath
from sage.all import GF, EllipticCurve

# E0: y^2 = x^3 + 6*x^2 + x  (j=287496), known endomorphism ring with 2i s.t. (2i)^2 = -4
# Auxiliary isogeny gamma = [u] + [v]*(2i)  of degree d = u^2 + 4*v^2
# Glue X0 x E_B -> Jac(H) via Kani's theorem, then Richelot (2,2)-isogeny chain
# Split test: Jac(H') splits as E x E' iff guess for next 3-isogeny step is correct
# Full attack loops over ternary digits of Bob's secret (x_i in {0,1,2})
print("Use castryck_decru_shortcut.sage: load('castryck_decru_shortcut.sage'); attack(E0, EB, P3_images)")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#elliptic-curve-isogenies

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
