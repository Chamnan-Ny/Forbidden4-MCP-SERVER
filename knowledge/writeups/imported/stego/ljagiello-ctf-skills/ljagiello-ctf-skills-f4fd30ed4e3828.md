# CTF Forensics - Advanced Steganography (Part 2) - EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F3618E067B6E670`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#exif-zlib-data-with-non-default-lsb-pixel-pattern-asis-ctf-finals-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s. The Stegano library supports custom generators; always check EXIF metadata for hints about which generator to use. The \x78\x9C bytes are the deflate magic — a reliable indicator of zlib-compressed content.

## Concept

Apply the documented EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- s. The Stegano library supports custom generators; always check EXIF metadata for hints about which generator to use. The \x78\x9C bytes are the deflate magic — a reliable indicato
- EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017)

## Tools

python, exiftool, zsteg

## Phases

### analysis: Recognize EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017)

s. The Stegano library supports custom generators; always check EXIF metadata for hints about which generator to use. The \x78\x9C bytes are the deflate magic — a reliable indicator of zlib-compressed content.

### exploitation: EXIF Zlib Data with Non-Default LSB Pixel Pattern (ASIS CTF Finals 2017)

Apply the documented exif zlib data with non-default lsb pixel pattern (asis ctf finals 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Extract EXIF ImageDescription
exiftool -ImageDescription image.jpg
# Or:
python3 -c "
from PIL import Image
img = Image.open('image.jpg')
desc = img._getexif()[270]  # Tag 270 = ImageDescription
print(repr(desc))
"

# Step 2: Base64-decode, then zlib-decompress
python3 -c "
import base64, zlib
desc = ''
decoded = base64.b64decode(desc)
print(zlib.decompress(decoded).decode())
"

# Step 3: Extract hidden data using Stegano with triangular_numbers generator
python3 -c "
from stegano import lsb
from stegano.lsb import generators
print(lsb.reveal('image.png', generators.triangular_numbers()))
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#exif-zlib-data-with-non-default-lsb-pixel-pattern-asis-ctf-finals-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
