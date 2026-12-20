# CTF Crypto - Exotic Algebraic Structures (Part 2) - Rabin Cryptosystem with Polynomial Primes (X-MAS 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01CF4B230ED08C15`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#rabin-cryptosystem-with-polynomial-primes-x-mas-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Rabin key generator derives p, q from a polynomial in a base value r, e.g. p = r^2 + 3, q = r^2 + 7. Modulus N = p*q is a polynomial in r; solve for r via iroot(N - known_constant, 4), then recover both primes and decrypt the four sqrt candidates in the usual way.

## Concept

Apply the documented Rabin Cryptosystem with Polynomial Primes (X-MAS 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Rabin Cryptosystem with Polynomial Primes (X-MAS 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Rabin key generator derives p, q from a polynomial in a base value r, e.g. p = r^2 + 3, q = r^2 + 7. Modulus N = p*q is a polynomial in r; solve for r via iroot(N - known_constant,
- Rabin Cryptosystem with Polynomial Primes (X-MAS 2018)

## Tools

python, gmpy2

## Phases

### analysis: Recognize Rabin Cryptosystem with Polynomial Primes (X-MAS 2018)

Rabin key generator derives p, q from a polynomial in a base value r, e.g. p = r^2 + 3, q = r^2 + 7. Modulus N = p*q is a polynomial in r; solve for r via iroot(N - known_constant, 4), then recover both primes and decrypt the four sqrt candidates in the usual way.

### exploitation: Rabin Cryptosystem with Polynomial Primes (X-MAS 2018)

Apply the documented rabin cryptosystem with polynomial primes (x-mas 2018) technique with challenge-specific parameters and inspect the result.

```python
from gmpy2 import iroot
from math import isqrt
# N = (r^2+3)(r^2+7) = r^4 + 10 r^2 + 21
# Solve u^2 + 10*u + 21 - N = 0 with u = r^2, then r = isqrt(u)
disc = 100 + 4 * (N - 21)
r, _ = iroot((isqrt(disc) - 10) // 2, 2)
p, q = r*r + 3, r*r + 7
x_p = pow(ct, (p+1)//4, p)
x_q = pow(ct, (q+1)//4, q)
# CRT combine x_p, x_q; flag is the candidate with known padding
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#rabin-cryptosystem-with-polynomial-primes-x-mas-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
