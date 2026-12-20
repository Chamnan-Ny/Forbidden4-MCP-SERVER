# CTF Crypto - Advanced Mathematical Attacks - Affine Cipher over Non-Prime Modulus (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3F36333FE42188A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#affine-cipher-over-non-prime-modulus-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

c = A @ p + b (mod m) where A is nxn matrix, m may not be prime (e.g., 65).

## Concept

Apply the documented Affine Cipher over Non-Prime Modulus (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Affine Cipher over Non-Prime Modulus (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- c = A @ p + b (mod m) where A is nxn matrix, m may not be prime (e.g., 65).
- Affine Cipher over Non-Prime Modulus (Nullcon 2026)

## Tools

python, radare2

## Phases

### analysis: Recognize Affine Cipher over Non-Prime Modulus (Nullcon 2026)

c = A @ p + b (mod m) where A is nxn matrix, m may not be prime (e.g., 65).

### exploitation: Affine Cipher over Non-Prime Modulus (Nullcon 2026)

Apply the documented affine cipher over non-prime modulus (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
def crt2(r1, m1, r2, m2):
    """CRT: x = r1 (mod m1) and x = r2 (mod m2)"""
    m1_inv = pow(m1, -1, m2)
    t = ((r2 - r1) * m1_inv) % m2
    return (r1 + m1 * t) % (m1 * m2)

def gauss_elim(A, b, mod):
    """Gaussian elimination over Z/modZ. A=matrix, b=vector, returns solution x."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]  # augmented matrix
    for col in range(n):
        pivot = next((r for r in range(col, n) if M[r][col] % mod), None)
        if pivot is None: continue
        M[col], M[pivot] = M[pivot], M[col]
        inv = pow(M[col][col], -1, mod)
        M[col] = [x * inv % mod for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] % mod:
                f = M[r][col]
                M[r] = [(M[r][j] - f * M[col][j]) % mod for j in range(n + 1)]
    return [M[i][n] % mod for i in range(n)]

# For m=65=5x13: Gaussian elimination in GF(5) and GF(13) separately
A5, b5 = A % 5, rhs % 5
A13, b13 = A % 13, rhs % 13
x5 = gauss_elim(A5, b5, mod=5)
x13 = gauss_elim(A13, b13, mod=13)
x = [crt2(x5[i], 5, x13[i], 13) for i in range(len(x5))]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#affine-cipher-over-non-prime-modulus-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
