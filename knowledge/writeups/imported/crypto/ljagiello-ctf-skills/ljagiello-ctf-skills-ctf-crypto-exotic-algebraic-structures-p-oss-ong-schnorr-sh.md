# CTF Crypto - Exotic Algebraic Structures (Part 2) - OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-844D85FE6865B986`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#oss-ong-schnorr-shamir-signature-forgery-via-pollards-method-sharifctf-8
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Given two valid OSS signatures, forge a signature for the product of their messages using Pollard's composition formula:

## Concept

Apply the documented OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8) technique when a challenge shows the same pattern.

## Objective

Apply the documented OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Given two valid OSS signatures, forge a signature for the product of their messages using Pollard's composition formula:
- OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

## Tools

python

## Phases

### analysis: Recognize OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

Given two valid OSS signatures, forge a signature for the product of their messages using Pollard's composition formula:

### exploitation: OSS (Ong-Schnorr-Shamir) Signature Forgery via Pollard's Method (SharifCTF 8)

Apply the documented oss (ong-schnorr-shamir) signature forgery via pollard's method (sharifctf 8) technique with challenge-specific parameters and inspect the result.

```python
# OSS signature: (x, y) valid for message m if x^2 + k*y^2 = m (mod n)
# Pollard's forgery for m1*m2:
def forge_product(x1, y1, x2, y2, k, n):
    X = (x1*x2 + k*y1*y2) % n
    Y = (x1*y2 - x2*y1) % n
    return X, Y
# (X, Y) is a valid signature for m1*m2 mod n
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#oss-ong-schnorr-shamir-signature-forgery-via-pollards-method-sharifctf-8

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
