# CTF Crypto - Advanced Mathematical Attacks - Polynomial CRT in GF(2)[x] (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D95CB462500D0537`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#polynomial-crt-in-gf2x-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server gives r = flag mod f where f is a random polynomial over GF(2).

## Concept

Apply the documented Polynomial CRT in GF(2)[x] (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Polynomial CRT in GF(2)[x] (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server gives r = flag mod f where f is a random polynomial over GF(2).
- Polynomial CRT in GF(2)[x] (Nullcon 2026)

## Tools

python

## Phases

### analysis: Recognize Polynomial CRT in GF(2)[x] (Nullcon 2026)

Server gives r = flag mod f where f is a random polynomial over GF(2).

### exploitation: Polynomial CRT in GF(2)[x] (Nullcon 2026)

Apply the documented polynomial crt in gf(2)[x] (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
def poly_crt(remainders, moduli):
    """CRT in GF(2)[x]: combine (r_i, f_i) pairs."""
    result, mod = remainders[0], moduli[0]
    for i in range(1, len(remainders)):
        g, s, t = poly_xgcd(mod, moduli[i])
        combined_mod = poly_mul(mod, moduli[i])
        result = poly_add(poly_mul(poly_mul(remainders[i], s), mod),
                         poly_mul(poly_mul(result, t), moduli[i]))
        result = poly_mod(result, combined_mod)
        mod = combined_mod
    return result, mod
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#polynomial-crt-in-gf2x-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
