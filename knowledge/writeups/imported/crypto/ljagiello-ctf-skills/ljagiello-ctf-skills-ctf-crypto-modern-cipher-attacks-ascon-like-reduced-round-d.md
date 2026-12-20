# CTF Crypto - Modern Cipher Attacks - Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2443E2786950617`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#ascon-like-reduced-round-differential-cryptanalysis-srdnlenctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Lightweight): 4-round Ascon-like permutation with reduced diffusion. Key-dependent biases in output-bit differentials allow key recovery via chosen input differences.

## Concept

Apply the documented Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Lightweight): 4-round Ascon-like permutation with reduced diffusion. Key-dependent biases in output-bit differentials allow key recovery via chosen input differences.
- Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

## Tools

python

## Phases

### analysis: Recognize Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

(Lightweight): 4-round Ascon-like permutation with reduced diffusion. Key-dependent biases in output-bit differentials allow key recovery via chosen input differences.

### exploitation: Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

Apply the documented ascon-like reduced-round differential cryptanalysis (srdnlenctf 2026) technique with challenge-specific parameters and inspect the result.

```python
def build_inverse(shifts=(19, 28)):
    """Construct GF(2) inverse matrix for Ascon-like linear layer: x ^= rot(x,19) ^ rot(x,28)."""
    # Build 64x64 matrix over GF(2)
    # Convention: (M*v)[i] = v[i] ^ v[(i+19)%64] ^ v[(i+28)%64], i.e. bit index
    # shifted UP by the shift. If your implementation rotates the other way
    # (Ascon's reference uses ROTR), mirror the index: M[out_bit][(out_bit-s)%64].
    M = [[0]*64 for _ in range(64)]
    for out_bit in range(64):
        M[out_bit][out_bit] = 1
        for shift in shifts:
            M[out_bit][(out_bit + shift) % 64] ^= 1
    # Gaussian elimination to find inverse
    aug = [row + [1 if i == j else 0 for j in range(64)] for i, row in enumerate(M)]
    for col in range(64):
        pivot = next(r for r in range(col, 64) if aug[r][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        for r in range(64):
            if r != col and aug[r][col]:
                aug[r] = [a ^ b for a, b in zip(aug[r], aug[col])]
    return [row[64:] for row in aug]
```

### analysis: Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026) (implementation 2)

Apply the documented ascon-like reduced-round differential cryptanalysis (srdnlenctf 2026) technique with challenge-specific parameters and inspect the result.

```python
# For each bit position, measure bias at two output positions
# 4 possible (k0[i], k1[i]) pairs → 4 centroid patterns
# Uses sign-pattern mask CMASK=0x73 to account for bit-position-dependent behavior
# Classify by minimum Euclidean distance in 2D bias space
CMASK = 0x73
for i in range(64):
    bias_j1, bias_j2 = measure_biases(i, samples)
    mask_bit = (CMASK >> (i % 8)) & 1
    centroids = centroid_table[mask_bit]  # Precomputed per-position centroids
    k0_bit, k1_bit = min(range(4), key=lambda c: euclidean_dist(
        (bias_j1, bias_j2), centroids[c]))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#ascon-like-reduced-round-differential-cryptanalysis-srdnlenctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
