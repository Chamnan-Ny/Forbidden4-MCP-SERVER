# CTF Forensics - Image Steganography - PNG Unused Palette Entry Steganography (ApoorvCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F223FF839CAE8F0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#png-unused-palette-entry-steganography-apoorvctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(The Gotham Files): Paletted PNG (8-bit indexed color) hides data in palette entries that no pixel references. The image uses indices 0-199 but the PLTE chunk has 256 entries — indices 200-255 contain hidden ASCII in their red channel values.

## Concept

Apply the documented PNG Unused Palette Entry Steganography (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented PNG Unused Palette Entry Steganography (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (The Gotham Files): Paletted PNG (8-bit indexed color) hides data in palette entries that no pixel references. The image uses indices 0-199 but the PLTE chunk has 256 entries — ind
- PNG Unused Palette Entry Steganography (ApoorvCTF 2026)

## Tools

python, file

## Phases

### analysis: Recognize PNG Unused Palette Entry Steganography (ApoorvCTF 2026)

(The Gotham Files): Paletted PNG (8-bit indexed color) hides data in palette entries that no pixel references. The image uses indices 0-199 but the PLTE chunk has 256 entries — indices 200-255 contain hidden ASCII in their red channel values.

### exploitation: PNG Unused Palette Entry Steganography (ApoorvCTF 2026)

Apply the documented png unused palette entry steganography (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import struct

def extract_unused_plte(png_path):
    img = Image.open(png_path)
    palette = img.getpalette()  # Flat list: [R0,G0,B0, R1,G1,B1, ...]
    pixels = list(img.getdata())
    used_indices = set(pixels)

    # Extract red channel from unused palette entries
    flag = ''
    for i in range(256):
        if i not in used_indices:
            r = palette[i * 3]  # Red channel
            if 32 <= r <= 126:
                flag += chr(r)
    return flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#png-unused-palette-entry-steganography-apoorvctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
