# CTF Crypto - Exotic Algebraic Structures (Part 2) - ElGamal over Matrices via Jordan Normal Form (SharifCTF 8)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62B861AB72500D2F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#elgamal-over-matrices-via-jordan-normal-form-sharifctf-8
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Discrete log on matrices: convert generator G to Jordan normal form, then extract exponent from off-diagonal elements.

## Concept

Apply the documented ElGamal over Matrices via Jordan Normal Form (SharifCTF 8) technique when a challenge shows the same pattern.

## Objective

Apply the documented ElGamal over Matrices via Jordan Normal Form (SharifCTF 8) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Discrete log on matrices: convert generator G to Jordan normal form, then extract exponent from off-diagonal elements.
- ElGamal over Matrices via Jordan Normal Form (SharifCTF 8)

## Tools

sage

## Phases

### analysis: Recognize ElGamal over Matrices via Jordan Normal Form (SharifCTF 8)

Discrete log on matrices: convert generator G to Jordan normal form, then extract exponent from off-diagonal elements.

### exploitation: ElGamal over Matrices via Jordan Normal Form (SharifCTF 8)

Apply the documented elgamal over matrices via jordan normal form (sharifctf 8) technique with challenge-specific parameters and inspect the result.

Documented artifact:
G = Matrix(GF(p), [[...]])  # generator matrix
H = Matrix(GF(p), [[...]])  # H = G^alpha
J, P = G.jordan_form(transformation=True)
H_prime = ~P * H * P  # H in Jordan basis
# For Jordan block with eigenvalue lambda:
# J^alpha has alpha * lambda^(alpha-1) on super-diagonal
# alpha = J[3][3] * H_prime[3][4] / H_prime[3][3]
alpha = int(J[3][3] * H_prime[3][4] / H_prime[4][4])

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#elgamal-over-matrices-via-jordan-normal-form-sharifctf-8

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
