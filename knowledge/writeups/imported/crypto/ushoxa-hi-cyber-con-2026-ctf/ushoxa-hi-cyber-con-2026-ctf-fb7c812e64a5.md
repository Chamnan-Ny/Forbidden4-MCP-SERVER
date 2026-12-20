# Cairn: Specification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84E2A1E203427A36`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Cairn/RULES.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cairn/RULES.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Let p be the prime given by the field p of challenge.json. Work in which is a field with p^2 elements (p = 3 mod 4, so i^2 + 1 is irreducible over GF(p)). Every element z of GF(p²) is written z = a + b*i with canonical integer representatives a, b ∈ [0, p). All integer coefficients occurring below are reduced modulo p into [0, p) before use.

## Concept

Let p be the prime given by the field p of challenge.json. Work in which is a field with p^2 elements (p = 3 mod 4, so i^2 + 1 is irreducible over GF(p)). Every element z of GF(p²) is written z = a + b*i with canonical integer representatives a, b ∈ [0, p). All integer coefficients occurring below are reduced modulo p into [0, p) before use.

## Objective

Reproduce the documented solution for Cairn: Specification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Field and notation
- 2. Canonical serialization
- 3. Parameters
- 5. Key derivation

## Phases

### analysis: 1. Field and notation

Let p be the prime given by the field p of challenge.json. Work in which is a field with p^2 elements (p = 3 mod 4, so i^2 + 1 is irreducible over GF(p)). Every element z of GF(p²) is written z = a + b*i with canonical integer representatives a, b ∈ [0, p). All integer coefficients occurring below are reduced modulo p into [0, p) before use.

Documented artifact:
GF(p^2) = GF(p)[i] / (i^2 + 1),

### analysis: 2. Canonical serialization

For z = a + b*i define the 64-byte string where LE32(x) is the 32-byte little-endian encoding of the integer x ∈ [0, p), least significant byte first, and || is byte-string concatenation.

Documented artifact:
ser(z) = LE32(a) || LE32(b),

### analysis: 3. Parameters

For each l ∈ L, the field phi maps l to a list of triples [x_exp, y_exp, coefficient], and the sum being over all triples of that list. Each Phi_l has integer coefficients, is symmetric in X and Y, and is monic of degree l + 1 in each variable; in particular f(Y) = Phi_l(j_i, Y) is monic of degree l + 1.

Documented artifact:
Phi_l(X, Y) = Σ  coefficient · X^x_exp · Y^y_exp

### analysis: 5. Key derivation

where "IsogenyLabyrinth" is the 16-byte ASCII string exactly as written, without a terminating newline.

Documented artifact:
key = SHA256( ser(j_T) || "IsogenyLabyrinth" ),

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Cairn/RULES.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cairn/RULES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
