# CTF Forensics - Image Steganography - Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5205331E66D7C11D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#conditional-lsb-extraction-near-black-pixel-filter-baltctf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Only pixels with R<=1 AND G<=1 AND B<=1 carry steganographic data. Standard LSB tools miss the data because they process all pixels.

## Concept

Apply the documented Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Only pixels with R<=1 AND G<=1 AND B<=1 carry steganographic data. Standard LSB tools miss the data because they process all pixels.
- Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013)

## Tools

python, zsteg

## Phases

### analysis: Recognize Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013)

Only pixels with R<=1 AND G<=1 AND B<=1 carry steganographic data. Standard LSB tools miss the data because they process all pixels.

### exploitation: Conditional LSB Extraction — Near-Black Pixel Filter (BaltCTF 2013)

Apply the documented conditional lsb extraction — near-black pixel filter (baltctf 2013) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
img = Image.open('image.png')
bits = ''
for pixel in img.getdata():
    r, g, b = pixel[0], pixel[1], pixel[2]
    if not (r <= 1 and g <= 1 and b <= 1):
        continue  # Skip non-carrier pixels
    bits += str(r & 1) + str(g & 1) + str(b & 1)
# Convert bits to bytes
flag = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits)-7, 8))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#conditional-lsb-extraction-near-black-pixel-filter-baltctf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
