# CTF Crypto - Advanced Mathematical Attacks - LWE Lattice Attack via CVP (EHAX 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1840DBC3E81C7F8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#lwe-lattice-attack-via-cvp-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Dream Labyrinth): Multi-layer challenge ending with Learning With Errors (LWE) recovery. Secret vector s in {-1, 0, 1}^n, public matrix A, ciphertext b = A*s + e (mod q).

## Concept

Apply the documented LWE Lattice Attack via CVP (EHAX 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented LWE Lattice Attack via CVP (EHAX 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- (Dream Labyrinth): Multi-layer challenge ending with Learning With Errors (LWE) recovery. Secret vector s in {-1, 0, 1}^n, public matrix A, ciphertext b = A*s + e (mod q).
- LWE Lattice Attack via CVP (EHAX 2026)

## Tools

python, pycryptodome, fpylll, numpy

## Phases

### analysis: Recognize LWE Lattice Attack via CVP (EHAX 2026)

(Dream Labyrinth): Multi-layer challenge ending with Learning With Errors (LWE) recovery. Secret vector s in {-1, 0, 1}^n, public matrix A, ciphertext b = A*s + e (mod q).

### exploitation: LWE Lattice Attack via CVP (EHAX 2026)

Apply the documented lwe lattice attack via cvp (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL, CVP, GSO
import numpy as np

q = 3329  # Common LWE modulus (Kyber uses this)
n = 256   # Secret dimension
m = 512   # Number of samples

# A is m×n matrix, b is m-vector, all mod q
# Construct lattice basis for CVP approach
# Lattice: rows of [q*I_m | 0] on top, [A^T | I_n] below
# Target: b

def solve_lwe_cvp(A, b, q, n, m):
    # Build lattice basis (m+n) × (m+n)
    dim = m + n
    B = IntegerMatrix(dim, dim)

    # Top m rows: q*I_m (ensures solutions mod q)
    for i in range(m):
        B[i, i] = q

    # Bottom n rows: A columns + identity
    for j in range(n):
        for i in range(m):
            B[m + j, i] = int(A[i][j])
        B[m + j, m + j] = 1

    # LLL reduce the basis
    LLL.reduction(B)

    # Target vector: (b | 0...0)
    target = [int(b[i]) for i in range(m)] + [0] * n

    # CVP via Babai's nearest plane (GSO.Mat.babai).
    # Exact alternative for small dims (<40): CVP.closest_vector(B, target).
    from fpylll import GSO
    M_gso = GSO.Mat(B)
    M_gso.update_gso()
    w = M_gso.babai(target)
    closest = B.multiply_left(w)

    # Extract secret from last n components
    s_candidate = [closest[m + j] for j in range(n)]

    # Project to ternary {-1, 0, 1}
    s = []
    for val in s_candidate:
        val_mod = val % q
        if val_mod == 0:
            s.append(0)
        elif val_mod == 1:
            s.append(1)
        elif val_mod == q - 1:
            s.append(-1)
        else:
            # Try closest ternary value
            s.append(min([-1, 0, 1], key=lambda t: abs((val_mod - t) % q)))
    return s

s = solve_lwe_cvp(A, b, q, n, m)
```

### analysis: LWE Lattice Attack via CVP (EHAX 2026) (implementation 2)

Apply the documented lwe lattice attack via cvp (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
# If server says big-endian but actually uses little-endian:
s_bytes_le = bytes([(v % 256) for v in s])  # little-endian
s_bytes_be = s_bytes_le[::-1]               # big-endian
# Try both interpretations for key derivation
```

### analysis: LWE Lattice Attack via CVP (EHAX 2026) (implementation 3)

Apply the documented lwe lattice attack via cvp (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
import hashlib
from Crypto.Cipher import AES

s_bytes = bytes([(v % 256) for v in s])

# Recover session nonce: XOR wrapped_nonce with hash of secret
session_nonce = bytes(a ^ b for a, b in
    zip(wrapped_nonce, hashlib.sha256(s_bytes).digest()[:16]))

# Derive AES key from secret + nonce
aes_key = hashlib.sha256(s_bytes + session_nonce).digest()

# Decrypt AES-GCM
cipher = AES.new(aes_key, AES.MODE_GCM, nonce=aes_nonce)
plaintext = cipher.decrypt_and_verify(ciphertext, tag)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#lwe-lattice-attack-via-cvp-ehax-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
