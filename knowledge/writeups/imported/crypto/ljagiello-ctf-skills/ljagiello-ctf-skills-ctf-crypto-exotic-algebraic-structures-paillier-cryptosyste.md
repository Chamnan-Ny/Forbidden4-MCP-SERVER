# CTF Crypto - Exotic Algebraic Structures - Paillier Cryptosystem Attack (SECCON 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14F6DA56D95DCD80`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#paillier-cryptosystem-attack-seccon-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The Paillier cryptosystem is a homomorphic encryption scheme where c = g^m * r^n mod n^2. When given oracle equations involving c, o, h values:

## Concept

Apply the documented Paillier Cryptosystem Attack (SECCON 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Paillier Cryptosystem Attack (SECCON 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The Paillier cryptosystem is a homomorphic encryption scheme where c = g^m * r^n mod n^2. When given oracle equations involving c, o, h values:
- Paillier Cryptosystem Attack (SECCON 2015)

## Tools

python, sympy

## Phases

### analysis: Recognize Paillier Cryptosystem Attack (SECCON 2015)

The Paillier cryptosystem is a homomorphic encryption scheme where c = g^m * r^n mod n^2. When given oracle equations involving c, o, h values:

### exploitation: Paillier Cryptosystem Attack (SECCON 2015)

Apply the documented paillier cryptosystem attack (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
from sympy import lcm, mod_inverse

# n = p * q (factored)
lam = lcm(p - 1, q - 1)  # Carmichael function
n2 = n * n

def L(x):
    return (x - 1) // n

# Compute mu
g_lam = pow(g, lam, n2)
mu = mod_inverse(L(g_lam), n)

# Decrypt
c_lam = pow(c, lam, n2)
m = (L(c_lam) * mu) % n
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#paillier-cryptosystem-attack-seccon-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
