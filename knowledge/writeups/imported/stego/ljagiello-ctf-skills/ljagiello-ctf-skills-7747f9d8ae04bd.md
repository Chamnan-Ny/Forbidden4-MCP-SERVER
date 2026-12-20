# CTF Forensics - Image Steganography - BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B4496256B37443F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#bmp-bitplane-qr-code-extraction-steghide-bypass-ctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Gold Challenge): BMP image with QR code hidden in a specific bitplane. Extract the QR code to obtain a steghide password.

## Concept

Apply the documented BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Gold Challenge): BMP image with QR code hidden in a specific bitplane. Extract the QR code to obtain a steghide password.
- BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025)

## Tools

python, file, steghide, numpy

## Phases

### analysis: Recognize BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025)

(Gold Challenge): BMP image with QR code hidden in a specific bitplane. Extract the QR code to obtain a steghide password.

### exploitation: BMP Bitplane QR Code Extraction + Steghide (BYPASS CTF 2025)

Apply the documented bmp bitplane qr code extraction + steghide (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import numpy as np

img = Image.open('challenge.bmp')
pixels = np.array(img)

# Extract individual bitplanes
for ch_idx, ch_name in enumerate(['R', 'G', 'B']):
    for bit in range(3):  # Check bits 0, 1, 2
        channel = pixels[:, :, ch_idx]
        bit_plane = ((channel >> bit) & 1) * 255
        Image.fromarray(bit_plane.astype(np.uint8)).save(f'_{bit}.png')

# Combined LSB across all channels
lsb_img = np.zeros_like(pixels)
for ch in range(3):
    lsb_img[:, :, ch] = (pixels[:, :, ch] & 1) * 255
Image.fromarray(lsb_img).save('lsb_all.png')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#bmp-bitplane-qr-code-extraction-steghide-bypass-ctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
