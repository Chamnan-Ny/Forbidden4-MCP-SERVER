# CTF Crypto - Advanced Mathematical Attacks - Coppersmith's Method (Close Private Keys)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12E38E873F7F4CCE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#coppersmiths-method-close-private-keys
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Duality of Key): Two RSA key pairs with d1 approx d2 (small difference).

## Concept

Apply the documented Coppersmith's Method (Close Private Keys) technique when a challenge shows the same pattern.

## Objective

Apply the documented Coppersmith's Method (Close Private Keys) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- (Duality of Key): Two RSA key pairs with d1 approx d2 (small difference).
- Coppersmith's Method (Close Private Keys)

## Tools

python, sage, fpylll, sympy

## Phases

### analysis: Recognize Coppersmith's Method (Close Private Keys)

(Duality of Key): Two RSA key pairs with d1 approx d2 (small difference).

### exploitation: Coppersmith's Method (Close Private Keys)

Apply the documented coppersmith's method (close private keys) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL
from sympy import Poly, symbols
import math
x = symbols("x")
# hg_matrix defined above -- reuse here

# From e1*d1 == 1 mod phi and e2*d2 == 1 mod phi:
# d2 - d1 == (e1*e2)^(-1) * (e1 - e2) mod p
r = (pow(e1 * e2, -1, N) * (e1 - e2)) % N
# f(x) = x - r  (monic, lc==1) with root x0 = d2-d1
f_coeffs = [(-r) % N, 1]
X = 2**128
beta = 0.5
B = IntegerMatrix.from_matrix(hg_matrix(f_coeffs, N, X, beta, m=4, t=1))
LLL.reduction(B)
roots = hg_small_roots(f_coeffs, N, X, beta=0.5, m=4, t=1)
if roots:
    x_val = int(roots[0])
    p = math.gcd(int(r - x_val) % N, N)
    q = N // p
else:
    roots = []  # no root -- try larger m/t or adjust X/beta
```

### analysis: Coppersmith's Method (Close Private Keys) (implementation 2)

Apply the documented coppersmith's method (close private keys) technique with challenge-specific parameters and inspect the result.

```python
# From e1*d1 == 1 mod phi and e2*d2 == 1 mod phi:
# d2 - d1 == (e1*e2)^(-1) * (e1 - e2) mod p

# Construct polynomial f(x) = (r - x) mod p where x = d2-d1
# Use Coppersmith small_roots() to find x

R. = PolynomialRing(Zmod(N))
r = inverse_mod(e1*e2, N) * (e1 - e2) % N
f = r - x
roots = f.small_roots(X=2^128, beta=0.5)  # Adjust bounds
# x = d2 - d1, recover p from gcd(f(x), N)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#coppersmiths-method-close-private-keys

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
