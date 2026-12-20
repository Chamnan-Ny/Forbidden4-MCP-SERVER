# CTF Forensics - Advanced Steganography (Part 2) - Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A96A5F7A6B063B7C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#pixel-wise-ecb-deduplication-for-image-recovery-backdoorctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

An image is encrypted by replacing each pixel's value with a hash (ECB-mode pixel encryption). Since the pixel value space is small (256 for grayscale, or limited palette), precompute a hash-to-pixel lookup table and remap each hash value back to the original pixel.

## Concept

Apply the documented Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- An image is encrypted by replacing each pixel's value with a hash (ECB-mode pixel encryption). Since the pixel value space is small (256 for grayscale, or limited palette), precomp
- Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017)

## Tools

python

## Phases

### analysis: Recognize Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017)

An image is encrypted by replacing each pixel's value with a hash (ECB-mode pixel encryption). Since the pixel value space is small (256 for grayscale, or limited palette), precompute a hash-to-pixel lookup table and remap each hash value back to the original pixel.

### exploitation: Pixel-Wise ECB Deduplication for Image Recovery (BackdoorCTF 2017)

Apply the documented pixel-wise ecb deduplication for image recovery (backdoorctf 2017) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import hashlib

img = Image.open('encrypted.png').convert('L')  # Grayscale
pixels = list(img.getdata())

# Build lookup table: hash(pixel) -> pixel value
# The encryption maps each unique pixel value to a unique hash
# Since the space is small (256 values), enumerate all possible originals
lookup = {}
for original_val in range(256):
    # Determine which hash function was used (MD5, SHA1, etc.)
    h = hashlib.md5(bytes([original_val])).hexdigest()
    lookup[h] = original_val

# Reconstruct: each "pixel" in encrypted image is actually a hash index
# For palette-based images, map color index -> original pixel
unique_colors = list(set(pixels))
color_map = {}
for i, color in enumerate(unique_colors):
    # ECB: identical pixels -> identical cipher values
    # Count unique values to confirm small space
    pass

# Simpler: if encrypted values are small integers (0-255 remapped)
# The structure is preserved — just find the right permutation
reconstructed = Image.new('L', img.size)
# Map each encrypted value back using the lookup
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#pixel-wise-ecb-deduplication-for-image-recovery-backdoorctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
