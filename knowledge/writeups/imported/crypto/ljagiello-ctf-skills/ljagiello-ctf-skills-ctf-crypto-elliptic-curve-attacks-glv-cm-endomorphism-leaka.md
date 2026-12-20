# CTF Crypto - Elliptic Curve Attacks - GLV / CM Endomorphism Leakage (d=-3/-4)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2182D53C3E6A9B55`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#glv-cm-endomorphism-leakage-d-3-4
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Curve has CM discriminant d = -3 (j=0, a=0, y^2=x^3+b, sextic twists, E: y^2=x^3+b has p ≡ 1 mod 3 gives endomorphism phi: (x,y)->(zeta*x, y)) or d=-4 (j=1728, a=..., y^2=x^3+a*x, quartic twists, phi: (x,y)->(-x, i*y) when p ≡ 1 mod 4). GLV uses phi to decompose scalar: kP = k1*P + k2*phi(P) with |k1|,|k2| ~ sqrt(n).

## Concept

Apply the documented GLV / CM Endomorphism Leakage (d=-3/-4) technique when a challenge shows the same pattern.

## Objective

Apply the documented GLV / CM Endomorphism Leakage (d=-3/-4) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Curve has CM discriminant d = -3 (j=0, a=0, y^2=x^3+b, sextic twists, E: y^2=x^3+b has p ≡ 1 mod 3 gives endomorphism phi: (x,y)->(zeta*x, y)) or d=-4 (j=1728, a=..., y^2=x^3+a*x,
- GLV / CM Endomorphism Leakage (d=-3/-4)

## Tools

python

## Phases

### analysis: Recognize GLV / CM Endomorphism Leakage (d=-3/-4)

Curve has CM discriminant d = -3 (j=0, a=0, y^2=x^3+b, sextic twists, E: y^2=x^3+b has p ≡ 1 mod 3 gives endomorphism phi: (x,y)->(zeta*x, y)) or d=-4 (j=1728, a=..., y^2=x^3+a*x, quartic twists, phi: (x,y)->(-x, i*y) when p ≡ 1 mod 4). GLV uses phi to decompose scalar: kP = k1*P + k2*phi(P) with |k1|,|k2| ~ sqrt(n).

### exploitation: GLV / CM Endomorphism Leakage (d=-3/-4)

Apply the documented glv / cm endomorphism leakage (d=-3/-4) technique with challenge-specific parameters and inspect the result.

```python
def has_glv_endomorphism(p, a, b):
    # j=0 => d=-3, j=1728 => d=-4
    if a == 0 and b != 0:
        # y^2 = x^3 + b, j=0
        return p % 3 == 1, "-3 (j=0, sextic)"
    if b == 0 and a != 0:
        # y^2 = x^3 + a*x, j=1728
        return p % 4 == 1, "-4 (j=1728, quartic)"
    # generic: compute j
    j = 1728 * (4*a**3) * pow(4*a**3 + 27*b*b, -1, p) % p if (4*a**3+27*b*b)%p!=0 else None
    if j == 0:
        return True, "-3"
    if j == 1728 % p:
        return True, "-4"
    return False, None
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#glv-cm-endomorphism-leakage-d-3-4

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
