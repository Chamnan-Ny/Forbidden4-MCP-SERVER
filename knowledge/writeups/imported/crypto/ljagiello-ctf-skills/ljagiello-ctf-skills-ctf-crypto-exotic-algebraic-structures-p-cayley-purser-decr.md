# CTF Crypto - Exotic Algebraic Structures (Part 2) - Cayley-Purser Decryption Without Private Key (TJCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9D93D03E6E01997`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#cayley-purser-decryption-without-private-key-tjctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Cayley-Purser is a matrix-based public-key system using 2x2 matrices modulo a prime. Public key is (alpha, beta, gamma) where gamma = alpha^r * beta * alpha^(-r) and epsilon = gamma^s. The private key is r, but decryption only needs a matrix H that satisfies H * gamma = gamma * H.

## Concept

Apply the documented Cayley-Purser Decryption Without Private Key (TJCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cayley-Purser Decryption Without Private Key (TJCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Cayley-Purser is a matrix-based public-key system using 2x2 matrices modulo a prime. Public key is (alpha, beta, gamma) where gamma = alpha^r * beta * alpha^(-r) and epsilon = gamm
- Cayley-Purser Decryption Without Private Key (TJCTF 2018)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize Cayley-Purser Decryption Without Private Key (TJCTF 2018)

Cayley-Purser is a matrix-based public-key system using 2x2 matrices modulo a prime. Public key is (alpha, beta, gamma) where gamma = alpha^r * beta * alpha^(-r) and epsilon = gamma^s. The private key is r, but decryption only needs a matrix H that satisfies H * gamma = gamma * H.

### exploitation: Cayley-Purser Decryption Without Private Key (TJCTF 2018)

Apply the documented cayley-purser decryption without private key (tjctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from sympy import Matrix
import operator

# Given public alpha, beta, gamma, epsilon, mu (ciphertext) as 2x2 Matrices over GF(p) (sympy/numpy)
def mat_inv(M, mod):
    det = int(M.det() % mod)
    inv_det = pow(det, -1, mod)
    adj = Matrix([[M[1,1], -M[0,1]], [-M[1,0], M[0,0]]])
    return (inv_det * adj) % mod

# Given public alpha, beta, gamma, epsilon, mu (ciphertext)
invalpha = mat_inv(alpha, p)
# Recover scaling entry h via elementwise division mod p
h_elems = (invalpha * gamma - gamma * beta) % p
h_denom = (beta - invalpha) % p
# Elementwise division mod p
h = Matrix([[ (h_elems[i,j] * pow(int(h_denom[i,j]), -1, p)) % p for j in range(2)] for i in range(2)])

H = (h[0,0] * Matrix.eye(2) + gamma) % p
H_inv = mat_inv(H, p)
plaintext = (H_inv * epsilon * H) * mu * (H_inv * epsilon * H) % p
```

### analysis: Cayley-Purser Decryption Without Private Key (TJCTF 2018) (implementation 2)

Apply the documented cayley-purser decryption without private key (tjctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import matrix, identity_matrix
import operator

# Given public alpha, beta, gamma, epsilon, mu (ciphertext)
invalpha = alpha.inverse()
# Recover scaling entry h via elementwise division
h_elems = (invalpha * gamma - gamma * beta)
h_denom = (beta - invalpha)
h = matrix([[h_elems[i][j] / h_denom[i][j] for j in range(2)] for i in range(2)])

H = h[0][0] * identity_matrix(2) + gamma
plaintext = (H.inverse() * epsilon * H) * mu * (H.inverse() * epsilon * H)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#cayley-purser-decryption-without-private-key-tjctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
