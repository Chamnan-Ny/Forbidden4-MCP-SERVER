---
id: ctf-crypto-modern-cipher-attacks-ascon-like-reduced-round-differential-cryptanalysis-srdnlenctf-2026
name: CTF Crypto - Modern Cipher Attacks - Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)
description: (Lightweight): 4-round Ascon-like permutation with reduced diffusion. Key-dependent biases in output-bit differentials allow key recovery via chosen input differences.
category: crypto
triggers: [ascon-like reduced-round differential cryptanalysis srdnlenc, general, crypto, ctf, modern, cipher, attacks, ascon-like, reduced-round, differential]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-ascon-like-reduced-round-d
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks - Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-ascon-like-reduced-round-differential-cryptanalysi-2e4ae48.json` (`TECH-F2443E2786950617`)
**Source validation:** `tested`

## When to use

- Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)
- general
- crypto

## Steps

### 1. Recognize Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

(Lightweight): 4-round Ascon-like permutation with reduced diffusion. Key-dependent biases in output-bit differentials allow key recovery via chosen input differences.

### 2. Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026)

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

### 3. Ascon-like Reduced-Round Differential Cryptanalysis (srdnlenCTF 2026) (implementation 2)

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

## Placeholders to review

`ROTR`, `CMASK`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
