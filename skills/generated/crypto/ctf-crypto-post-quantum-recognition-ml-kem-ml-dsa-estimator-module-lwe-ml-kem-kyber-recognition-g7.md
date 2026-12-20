---
id: ctf-crypto-post-quantum-recognition-ml-kem-ml-dsa-estimator-module-lwe-ml-kem-kyber-recognition-g7
name: CTF Crypto - Post-Quantum Recognition (ML-KEM / ML-DSA / Estimator) - Module-LWE / ML-KEM (Kyber) Recognition (G7)
description: Standardized: ML-KEM (Kyber), ML-DSA (Dilithium) -- NIST PQC. CTF gives q=3329, N=256, rank k=2/3/4.
category: crypto
triggers: [module-lwe ml-kem kyber recognition g7, lattice, crypto, ctf, post-quantum, recognition, ml-kem, ml-dsa, estimator, module-lwe]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-post-quantum-recognition-ml-k-module-lwe-ml-kem
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Post-Quantum Recognition (ML-KEM / ML-DSA / Estimator) - Module-LWE / ML-KEM (Kyber) Recognition (G7)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-post-quantum-recognition-ml-k-module-lwe-ml-kem.json` (`TECH-0A021A966B33E0A6`)
**Source validation:** `tested`

## When to use

- Module-LWE / ML-KEM (Kyber) Recognition (G7)
- lattice
- crypto

## Steps

### 1. Recognize Module-LWE / ML-KEM (Kyber) Recognition (G7)

Standardized: ML-KEM (Kyber), ML-DSA (Dilithium) -- NIST PQC. CTF gives q=3329, N=256, rank k=2/3/4.

### 2. Module-LWE / ML-KEM (Kyber) Recognition (G7)

Apply the documented module-lwe / ml-kem (kyber) recognition (g7) technique with challenge-specific parameters and inspect the result.

```python
# flatten Module-LWE to plain LWE for lattice attack (SandboxAQ style)
def flatten_mlkem(A_poly, s_poly=None, e_poly=None, q=3329):
    """A_poly: k x k list of polys length 256, s_poly: k polys.
    Returns A_flat (256k x 256k), s_flat (256k), e_flat (256k).
    Each poly -> 256x256 negacyclic matrix.
    """
    k = len(A_poly)
    N = 256
    dim = k * N
    A_flat = [[0] * dim for _ in range(dim)]
    for i in range(k):
        for j in range(k):
            poly = list(A_poly[i][j]) + [0] * (N - len(A_poly[i][j]))
            for r in range(N):
                for c in range(N):
                    if r >= c:
                        A_flat[i * N + r][j * N + c] = poly[r - c] % q
                    else:
                        A_flat[i * N + r][j * N + c] = (-poly[N + r - c]) % q
    s_flat = []
    if s_poly is not None:
        for s in s_poly:
            s_flat.extend(list(s) + [0] * (N - len(s)))
    e_flat = []
    if e_poly is not None:
        for e in e_poly:
            e_flat.extend(list(e) + [0] * (N - len(e)))
    return A_flat, s_flat, e_flat
```

## Placeholders to review

`LWE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
