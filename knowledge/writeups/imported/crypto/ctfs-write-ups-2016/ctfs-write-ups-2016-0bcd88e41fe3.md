# IceCTF-2016 : rsa-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-630D088EF058F61C`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/crypto/rsa-50/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/crypto/rsa-50/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

Using the wikipedia page for RSA as reference, p and q are our two prime numbers which multiply to make the public modulus N. The letter c represents the encryption key, and letter d represents the decryption key. In terms of math, the modulus operator uses two numbers, ex. A mod B (or in programming usually A % B). This operator divides A by B and returns the remainder. Therefore, 11 mod 5 would equal 1, because 5 goes into 11 twice (to make 10) and has a remainder of 1 (11 - 10). Modulus is an useful operator only when A is greater than B. The description mentions John doesn't know what he is doing with RSA, which is evident in the cipher. Wikipedia tells us the following formulas: We have

## Concept

Using the wikipedia page for RSA as reference, p and q are our two prime numbers which multiply to make the public modulus N. The letter c represents the encryption key, and letter d represents the decryption key. In terms of math, the modulus operator uses two numbers, ex. A mod B (or in programming usually A % B). This operator divides A by B and returns the remainder. Therefore, 11 mod 5 would equal 1, because 5 goes into 11 twice (to make 10) and has a remainder of 1 (11 - 10). Modulus is an useful operator only when A is greater than B. The description mentions John doesn't know what he is doing with RSA, which is evident in the cipher. Wikipedia tells us the following formulas: We have

## Objective

Reproduce the documented solution for IceCTF-2016 : rsa-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

john

## Phases

### analysis: Writeup

Using the wikipedia page for RSA as reference, p and q are our two prime numbers which multiply to make the public modulus N. The letter c represents the encryption key, and letter d represents the decryption key. In terms of math, the modulus operator uses two numbers, ex. A mod B (or in programming usually A % B). This operator divides A by B and returns the remainder. Therefore, 11 mod 5 would equal 1, because 5 goes into 11 twice (to make 10) and has a remainder of 1 (11 - 10). Modulus is an

Documented artifact:
N = p * q
e * d = 1 mod phi
phi = p * q

**Expected:** returns the remainder.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/crypto/rsa-50/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/crypto/rsa-50/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
