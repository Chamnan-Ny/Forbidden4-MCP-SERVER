# CTF Crypto - Elliptic Curve Attacks - Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F21C684BC6B431A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#singular-curve-ecdlp-to-additivemultiplicative-group-hxp-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge publishes an "elliptic curve" that is actually singular -- its discriminant is zero. Compute the singularity by finding the double root of f(x) = x^3 + ax + b. Map the curve to either the additive group (GF(p), +) (cusp) or the multiplicative group GF(p)^* (node) where DLP is easy.

## Concept

Apply the documented Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Challenge publishes an "elliptic curve" that is actually singular -- its discriminant is zero. Compute the singularity by finding the double root of f(x) = x^3 + ax + b. Map the cu
- Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018)

## Tools

python

## Phases

### analysis: Recognize Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018)

Challenge publishes an "elliptic curve" that is actually singular -- its discriminant is zero. Compute the singularity by finding the double root of f(x) = x^3 + ax + b. Map the curve to either the additive group (GF(p), +) (cusp) or the multiplicative group GF(p)^* (node) where DLP is easy.

### exploitation: Singular Curve ECDLP to Additive/Multiplicative Group (hxp 2018)

Apply the documented singular curve ecdlp to additive/multiplicative group (hxp 2018) technique with challenge-specific parameters and inspect the result.

```python
# Find singular point r
P. = PolynomialRing(GF(p))
f = x^3 + a*x + b
r = (f.derivative()).roots()[0][0]
# Shift curve so singularity is at origin
# Then map (x, y) -> (x - r) / y  for nodal singularity
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#singular-curve-ecdlp-to-additivemultiplicative-group-hxp-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
