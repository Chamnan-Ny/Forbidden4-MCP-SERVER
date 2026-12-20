# Masked AES Side-Channel Analysis: SecLeaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEB7C1B0B530ACC2`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: crypto/thrid-order-forest.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/crypto/thrid-order-forest.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Initial Reconnaissance and Artifact Inspection 2. Clock Jitter and Phase Realignment 3. 3-Share Non-Linear Profiling and Site Identification 4. Fast Walsh-Hadamard Transform (FWHT) Spectral Distinguisher 5. Key Recovery and Decryption 6. Identified Decoys and Traps 7. Flag

## Concept

Category: Cryptography / Hardware Side-Channel Analysis (SCA) Points: 500 Author: 5h1kh4r Objective: Recover the 128-bit AES key from 60,000 desynchronized power traces protected by a 3-share Boolean masking scheme with unknown linear bitline scrambling (linear_wire), then decrypt capsule.json via AES-128-GCM.

## Objective

Reproduce the documented solution for Masked AES Side-Channel Analysis: SecLeaf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Clock Jitter and Phase Realignment
- 3. 3-Share Non-Linear Profiling and Site Identification
- 4. Fast Walsh-Hadamard Transform (FWHT) Spectral Distinguisher
- 5. Key Recovery and Decryption

## Tools

python

## Phases

### analysis: 2. Clock Jitter and Phase Realignment

Inspecting the first 3 samples of each trace reveals an artificial synchronization marker (110) at index phi in {0, 1, 2}. Aligning traces from sample phi + 1 removes the clock jitter and yields an exact 192-sample window (16 bytes x 12 clock cycles):

```python
phases = np.argmax(traces[:, :3] == 110, axis=1)
aligned = np.zeros((N, 192), dtype=np.float32)
for p in (0, 1, 2):
    idx = np.where(phases == p)[0]
    aligned[idx] = traces[idx, p + 1 : p + 1 + 192]
```

**Expected:** reveals an artificial synchronization marker (110) at index phi in {0, 1, 2}.

### analysis: 3. 3-Share Non-Linear Profiling and Site Identification

The hardware masking splits each S-box output into 3 shares: S1 = hw(a) - 4 S2 = hw(b) - 4 S3 = hw(z ^ a ^ b) - 4 Lower-order cross-moments average to zero, so only the third-order product retains leakage: Testing all 220 triplet combinations per 12-sample byte slot identifies the physical leakage sites with more than 8.7 sigma certainty:

Documented artifact:
E[S1 * S2 * S3 | z] = (hw(z) - 4) / 4

### analysis: 4. Fast Walsh-Hadamard Transform (FWHT) Spectral Distinguisher

Standard CPA fails because linear_wire scrambles the bitlines with an unknown 8x8 invertible matrix. However, the third-order product decomposes into exactly 8 Walsh basis functions, one per row of secret_rows: Evaluating the Fast Walsh-Hadamard Transform over the conditional means across all 256 key candidates gives: Wrong key candidates produce diffuse Gaussian noise. The correct key candidate concentrates into 8 sharp negative spectral peaks (Z > 10 sigma).

Documented artifact:
E[S1 * S2 * S3 | x] = -1/8 * sum_j((-1)^(x . row_j))

### exploitation: 5. Key Recovery and Decryption

Recovered AES key (hex): Key bytes: Decrypting capsule.json with AES-128-GCM recovers the flag in about 3 seconds.

**Expected:** 2f1aa90f9774de5a29ef06a881d5ee68
...
[0x2f, 0x1a, 0xa9, 0x0f, 0x97, 0x74, 0xde, 0x5a, 0x29, 0xef, 0x06, 0xa8, 0x81, 0xd5, 0xee, 0x68]

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `crypto/thrid-order-forest.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/crypto/thrid-order-forest.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
