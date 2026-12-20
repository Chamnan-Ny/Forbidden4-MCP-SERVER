# CTF Crypto - Advanced Mathematical Attacks - Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5046684DE72A78F6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#hensels-lemma-polynomial-root-lifting-mod-pk-confidence-ctf-2019-teaser
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Bro, do you even lift?): Challenge gives a polynomial P(x) whose unique root mod N = p^k is the flag, where p is a small known prime and k is large (e.g. p ~ 2^16, k = 100). Brute force over p^k is hopeless, but Hensel's lemma lifts any simple root mod p to a unique root mod p^k via Newton iteration: given P(r) ≡ 0 mod p^i, the lift is r' = r - P(r) * inverse(P'(r), p) mod p^(i+1). Factor out the intermediate reductions to mod p^(i+1) each step or the integers blow up exponentially.

## Concept

Apply the documented Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Bro, do you even lift?): Challenge gives a polynomial P(x) whose unique root mod N = p^k is the flag, where p is a small known prime and k is large (e.g. p ~ 2^16, k = 100). Brute
- Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser)

(Bro, do you even lift?): Challenge gives a polynomial P(x) whose unique root mod N = p^k is the flag, where p is a small known prime and k is large (e.g. p ~ 2^16, k = 100). Brute force over p^k is hopeless, but Hensel's lemma lifts any simple root mod p to a unique root mod p^k via Newton iteration: given P(r) ≡ 0 mod p^i, the lift is r' = r - P(r) * inverse(P'(r), p) mod p^(i+1). Factor out the intermediate reductions to mod p^(i+1) each step or the integers blow up exponentially.

### exploitation: Hensel's Lemma: Polynomial Root Lifting mod p^k (CONFidence CTF 2019 Teaser)

Apply the documented hensel's lemma: polynomial root lifting mod p^k (confidence ctf 2019 teaser) technique with challenge-specific parameters and inspect the result.

```python
from sympy import Poly, symbols
x = symbols('x')
pol = Poly(..., x, domain='ZZ')  # polynomial with huge coefficients
p     = 35671
k     = 100

# Step 1: roots mod p (small, enumerable)
roots_p = [r for r in range(p) if pol(r) % p == 0]

# Step 2: Newton lift to p, p^2, ..., p^k
def hensel_lift(pol, root, p, k):
    dpol = pol.derivative()
    r = root
    mod = p
    for i in range(1, k):
        mod_next = mod * p
        # r' = r - P(r) * inverse(P'(r), p) mod p^(i+1)
        inv = pow(int(dpol(r)) % p, -1, p)
        r = (r - int(pol(r)) * inv) % mod_next
        mod = mod_next
    return r

flag_int = hensel_lift(pol, roots_p[0], p, k)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#hensels-lemma-polynomial-root-lifting-mod-pk-confidence-ctf-2019-teaser

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
