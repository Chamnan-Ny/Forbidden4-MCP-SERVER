# CTF Forensics - Image Steganography - Pixel Coordinate Chain Steganography (H4ckIT CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-951DD1381E183484`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#pixel-coordinate-chain-steganography-h4ckit-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Each pixel encodes a data byte in the red channel and the coordinates of the next pixel to read in the green and blue channels, forming a linked-list traversal through the image.

## Concept

Apply the documented Pixel Coordinate Chain Steganography (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Pixel Coordinate Chain Steganography (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Each pixel encodes a data byte in the red channel and the coordinates of the next pixel to read in the green and blue channels, forming a linked-list traversal through the image.
- Pixel Coordinate Chain Steganography (H4ckIT CTF 2016)

## Tools

python

## Phases

### analysis: Recognize Pixel Coordinate Chain Steganography (H4ckIT CTF 2016)

Each pixel encodes a data byte in the red channel and the coordinates of the next pixel to read in the green and blue channels, forming a linked-list traversal through the image.

### exploitation: Pixel Coordinate Chain Steganography (H4ckIT CTF 2016)

Apply the documented pixel coordinate chain steganography (h4ckit ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image

def extract_coordinate_chain(image_path, start_x=0, start_y=0):
    """Follow coordinate chain: R=data, G=next_x, B=next_y"""
    img = Image.open(image_path)
    flag = ""
    x, y = start_x, start_y
    visited = set()

    while (x, y) not in visited:
        visited.add((x, y))
        r, g, b = img.getpixel((x, y))[:3]

        if r == 0:  # null terminator
            break

        flag += chr(r)
        x, y = g, b  # next pixel coordinates from green and blue channels

    return flag

# Variants:
# - (R,G) = coordinates, B = data byte
# - Coordinates stored as (G*256+B) for images wider than 256px
# - Starting pixel indicated by metadata or known offset
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#pixel-coordinate-chain-steganography-h4ckit-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
