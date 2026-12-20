# CTF Crypto - Post-Quantum Recognition (ML-KEM / ML-DSA / Estimator) - Module-LWE / ML-KEM (Kyber) Recognition (G7)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A021A966B33E0A6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/post-quantum.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/post-quantum.md#module-lwe-ml-kem-kyber-recognition-g7
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Standardized: ML-KEM (Kyber), ML-DSA (Dilithium) -- NIST PQC. CTF gives q=3329, N=256, rank k=2/3/4.

## Concept

Apply the documented Module-LWE / ML-KEM (Kyber) Recognition (G7) technique when a challenge shows the same pattern.

## Objective

Apply the documented Module-LWE / ML-KEM (Kyber) Recognition (G7) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Standardized: ML-KEM (Kyber), ML-DSA (Dilithium) -- NIST PQC. CTF gives q=3329, N=256, rank k=2/3/4.
- Module-LWE / ML-KEM (Kyber) Recognition (G7)

## Tools

python

## Phases

### analysis: Recognize Module-LWE / ML-KEM (Kyber) Recognition (G7)

Standardized: ML-KEM (Kyber), ML-DSA (Dilithium) -- NIST PQC. CTF gives q=3329, N=256, rank k=2/3/4.

### exploitation: Module-LWE / ML-KEM (Kyber) Recognition (G7)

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

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/post-quantum.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/post-quantum.md#module-lwe-ml-kem-kyber-recognition-g7

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
