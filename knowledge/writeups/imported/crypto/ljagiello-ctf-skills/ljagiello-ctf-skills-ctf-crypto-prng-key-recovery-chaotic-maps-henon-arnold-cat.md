# CTF Crypto - PRNG & Key Recovery - Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43C4ADA20A6136C8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#chaotic-maps-henon-arnold-cat-map-image-scrambling
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Image encryption via chaotic maps: Henon map shuffles pixel positions or XORs keystream; Arnold cat map permutes N x N blocks with matrix [[1,p],[q,p*q+1]] mod N. The first scrambling weakens quickly — brute-force the chaotic seed + map parameters and score with PNG header.

## Concept

Apply the documented Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling) technique when a challenge shows the same pattern.

## Objective

Apply the documented Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Image encryption via chaotic maps: Henon map shuffles pixel positions or XORs keystream; Arnold cat map permutes N x N blocks with matrix [[1,p],[q,p*q+1]] mod N. The first scrambl
- Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling)

## Tools

python, sage

## Phases

### analysis: Recognize Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling)

Image encryption via chaotic maps: Henon map shuffles pixel positions or XORs keystream; Arnold cat map permutes N x N blocks with matrix [[1,p],[q,p*q+1]] mod N. The first scrambling weakens quickly — brute-force the chaotic seed + map parameters and score with PNG header.

### exploitation: Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling)

Apply the documented chaotic maps — henon & arnold cat map (image scrambling) technique with challenge-specific parameters and inspect the result.

Documented artifact:
x_{n+1} = 1 - a*x_n^2 + y_n
y_{n+1} = b*x_n
a = 1.4, b = 0.3  (classic chaotic regime)

### analysis: Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling) (implementation 2)

Apply the documented chaotic maps — henon & arnold cat map (image scrambling) technique with challenge-specific parameters and inspect the result.

```python
def henon(x, y, a=1.4, b=0.3):
    x_next = 1 - a*x*x + y
    y_next = b*x
    return x_next, y_next

def henon_keystream(x0, y0, n, a=1.4, b=0.3):
    x, y = x0, y0
    ks = []
    for _ in range(n):
        x, y = henon(x, y, a, b)
        ks.append(int(abs(x) * 1e9) & 0xff)  # challenge-specific extraction
    return bytes(ks)

# Brute-force x0 when quantized to 4 decimals (10000 possibilities per y0)
def brute_henon(cipher, y0=0.0):
    best = (None, -1)
    for x0_int in range(-10000, 10000):
        x0 = x0_int / 10000
        ks = henon_keystream(x0, y0, len(cipher))
        pt = bytes(c ^ k for c, k in zip(cipher, ks))
        # PNG header scoring: 89 50 4E 47 0D 0A 1A 0A
        score = sum(1 for a, b in zip(pt[:8], b'\x89PNG\r\n\x1a\n') if a == b)
        if score > best[1]:
            best = ((x0, y0, pt), score)
            if score == 8:
                return best[0]
    return best[0]
```

### analysis: Chaotic Maps — Henon & Arnold Cat Map (Image Scrambling) (implementation 3)

Apply the documented chaotic maps — henon & arnold cat map (image scrambling) technique with challenge-specific parameters and inspect the result.

**Expected:** [x'] = [[1, p    ]] [x]  mod N
[y']   [[q, p*q+1]] [y]

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#chaotic-maps-henon-arnold-cat-map-image-scrambling

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
