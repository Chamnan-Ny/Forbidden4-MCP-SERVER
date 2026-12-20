# CTF Forensics - Image Steganography - Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-140EC8B759F004E5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#seed-based-pixel-permutation-multi-bitplane-qr-l3m0nctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Lost Signal): Image with randomized pixel colors hides a QR code. Pixels are visited in a seed-determined permutation order, and data is interleaved across multiple bitplanes of the luminance (Y) channel.

## Concept

Apply the documented Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Lost Signal): Image with randomized pixel colors hides a QR code. Pixels are visited in a seed-determined permutation order, and data is interleaved across multiple bitplanes of t
- Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025)

## Tools

python, numpy

## Phases

### analysis: Recognize Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025)

(Lost Signal): Image with randomized pixel colors hides a QR code. Pixels are visited in a seed-determined permutation order, and data is interleaved across multiple bitplanes of the luminance (Y) channel.

### exploitation: Seed-Based Pixel Permutation + Multi-Bitplane QR (L3m0nCTF 2025)

Apply the documented seed-based pixel permutation + multi-bitplane qr (l3m0nctf 2025) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import numpy as np

SEED = 739391  # Given or brute-forced

# 1. Extract Y channel
img = Image.open("challenge.png").convert("YCbCr")
Y = np.array(img.split()[0], dtype=np.uint8)
h, w = Y.shape

# 2. Generate deterministic pixel permutation
rng = np.random.RandomState(SEED)
perm = np.arange(h * w)
rng.shuffle(perm)

# 3. Extract bits from multiple bitplanes (interleaved)
bitplanes = [0, 1]  # LSB0 and LSB1
total_bits = h * w
bits = np.zeros(total_bits, dtype=np.uint8)

for i in range(total_bits):
    pix_idx = perm[i // len(bitplanes)]
    bp = bitplanes[i % len(bitplanes)]
    y, x = divmod(pix_idx, w)
    bits[i] = (Y[y, x] >> bp) & 1

# 4. Reconstruct QR code
qr = bits.reshape((h, w))
qr_img = Image.fromarray((255 * (1 - qr)).astype(np.uint8))
qr_img.save("recovered_qr.png")
# zbarimg recovered_qr.png
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#seed-based-pixel-permutation-multi-bitplane-qr-l3m0nctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
