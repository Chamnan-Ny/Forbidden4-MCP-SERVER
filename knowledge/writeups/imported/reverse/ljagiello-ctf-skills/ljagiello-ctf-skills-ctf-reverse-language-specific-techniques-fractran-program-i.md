# CTF Reverse - Language-Specific Techniques - FRACTRAN Program Inversion (Boston Key Party 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2D07855B8BF4042`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#fractran-program-inversion-boston-key-party-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

FRACTRAN: an esoteric language where computation is iterated multiplication by a fraction table. Input is encoded as prime factorization (ASCII values as exponents of sequential primes). To invert: swap each fraction's numerator and denominator, run the "success" output backward through the inverted program.

## Concept

Apply the documented FRACTRAN Program Inversion (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented FRACTRAN Program Inversion (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- FRACTRAN: an esoteric language where computation is iterated multiplication by a fraction table. Input is encoded as prime factorization (ASCII values as exponents of sequential pr
- FRACTRAN Program Inversion (Boston Key Party 2016)

## Tools

python

## Phases

### analysis: Recognize FRACTRAN Program Inversion (Boston Key Party 2016)

FRACTRAN: an esoteric language where computation is iterated multiplication by a fraction table. Input is encoded as prime factorization (ASCII values as exponents of sequential primes). To invert: swap each fraction's numerator and denominator, run the "success" output backward through the inverted program.

### exploitation: FRACTRAN Program Inversion (Boston Key Party 2016)

Apply the documented fractran program inversion (boston key party 2016) technique with challenge-specific parameters and inspect the result.

```python
# Original: for each step, find first fraction where n*frac is integer
def fractran_step(n, fractions):
    for num, den in fractions:
        if (n * num) % den == 0:
            return (n * num) // den
    return None  # Halt

# Inversion: swap num/denom in fraction table
inverted = [(d, n) for n, d in fraction_table]
# Run target output through inverted program to recover input
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#fractran-program-inversion-boston-key-party-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
