# CTF Crypto - Modern Cipher Attacks (Part 3) - SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A898418F1D24B6D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#sha-256-basis-attack-for-xor-aggregate-hash-bypass-34c3-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Find 256 files whose SHA-256 hashes form a basis for Z_2^256. Then for any target hash, compute which subset of basis files XORs to produce the desired hash difference. This breaks systems that verify integrity via XOR(sha256(file_i)) == expected.

## Concept

Apply the documented SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Find 256 files whose SHA-256 hashes form a basis for Z_2^256. Then for any target hash, compute which subset of basis files XORs to produce the desired hash difference. This breaks
- SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017)

Find 256 files whose SHA-256 hashes form a basis for Z_2^256. Then for any target hash, compute which subset of basis files XORs to produce the desired hash difference. This breaks systems that verify integrity via XOR(sha256(file_i)) == expected.

### exploitation: SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017)

Apply the documented sha-256 basis attack for xor-aggregate hash bypass (34c3 ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# 1. Generate ~300 random valid Python files
# 2. Compute SHA-256 of each -> 256-bit vectors over GF(2)
# 3. Gaussian elimination to find 256 linearly independent vectors
# 4. Target: h_new XOR (XOR of sha256(basis_files)) = h_orig
# 5. Solve the linear system to find which basis files to include
from sympy import Matrix

M = Matrix([hash_to_bits(sha256(f)) for f in basis_files])
target = Matrix([hash_to_bits(sha256(malicious_zip))[i] ^ hash_to_bits(original_hash)[i] for i in range(256)])
# Solve M^T * x = target over GF(2) (solve_left => x*M = target => M^T*x = target)
solution = M.T.gauss_jordan_solve(target)  # reduce mod 2; or use rref iszerofunc
# For GF(2), reduce entries mod 2 after rref
```

### analysis: SHA-256 Basis Attack for XOR-Aggregate Hash Bypass (34C3 CTF 2017) (implementation 2)

Apply the documented sha-256 basis attack for xor-aggregate hash bypass (34c3 ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# 1. Generate ~300 random valid Python files
# 2. Compute SHA-256 of each -> 256-bit vectors over GF(2)
# 3. Gaussian elimination to find 256 linearly independent vectors
# 4. Target: h_new XOR (XOR of sha256(basis_files)) = h_orig
# 5. Solve the linear system to find which basis files to include
from sage.all import GF, matrix
M = matrix(GF(2), [hash_to_bits(sha256(f)) for f in basis_files])
target = hash_to_bits(sha256(malicious_zip)) ^ hash_to_bits(original_hash)
solution = M.solve_left(target)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#sha-256-basis-attack-for-xor-aggregate-hash-bypass-34c3-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
