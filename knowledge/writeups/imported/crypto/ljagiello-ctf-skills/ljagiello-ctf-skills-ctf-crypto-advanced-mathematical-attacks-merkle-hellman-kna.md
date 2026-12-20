# CTF Crypto - Advanced Mathematical Attacks - Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3067FC95815A47D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#merkle-hellman-knapsack-cryptosystem-via-lll-asis-2014
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The Merkle-Hellman knapsack is a broken asymmetric scheme. Given public key P = [p0, ..., pn-1] and ciphertext C (sum of selected public key elements), recover the binary plaintext vector:

## Concept

Apply the documented Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014) technique when a challenge shows the same pattern.

## Objective

Apply the documented Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- The Merkle-Hellman knapsack is a broken asymmetric scheme. Given public key P = [p0, ..., pn-1] and ciphertext C (sum of selected public key elements), recover the binary plaintext
- Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014)

## Tools

python, sage, fpylll

## Phases

### analysis: Recognize Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014)

The Merkle-Hellman knapsack is a broken asymmetric scheme. Given public key P = [p0, ..., pn-1] and ciphertext C (sum of selected public key elements), recover the binary plaintext vector:

### exploitation: Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014)

Apply the documented merkle-hellman knapsack cryptosystem via lll (asis 2014) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL

nbit = len(pubKey)
rows = [[0]*(nbit+1) for _ in range(nbit+1)]
for i in range(nbit):
    rows[i][i] = 1
    rows[i][nbit] = int(pubKey[i])
rows[nbit][nbit] = -int(encoded)
A = IntegerMatrix.from_matrix(rows)
LLL.reduction(A)

# Find row with last element == 0 and all others in {0, 1}
for row in A:
    if row[-1] == 0 and all(b in (0, 1) for b in row[:-1]):
        plaintext_bits = list(row[:-1])
        break
```

### analysis: Merkle-Hellman Knapsack Cryptosystem via LLL (ASIS 2014) (implementation 2)

Apply the documented merkle-hellman knapsack cryptosystem via lll (asis 2014) technique with challenge-specific parameters and inspect the result.

```python
# Sage
nbit = len(pubKey)
A = Matrix(ZZ, nbit + 1, nbit + 1)

# Identity matrix in upper-left (tracks which elements are selected)
for i in range(nbit):
    A[i, i] = 1
    A[i, nbit] = pubKey[i]

# Target sum in bottom-right
A[nbit, nbit] = -int(encoded)

# LLL reduction finds short vector where last element is 0
res = A.LLL()

# Find row with last element == 0 and all others in {0, 1}
for row in res:
    if row[-1] == 0 and all(b in (0, 1) for b in row[:-1]):
        plaintext_bits = list(row[:-1])
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#merkle-hellman-knapsack-cryptosystem-via-lll-asis-2014

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
