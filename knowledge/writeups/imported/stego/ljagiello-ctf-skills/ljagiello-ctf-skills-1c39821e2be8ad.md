# CTF Forensics - Advanced Steganography (Part 2) - Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86CBEFAE88E5CDA0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#arnolds-cat-map-image-descrambling-nuit-du-hack-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

but retains the correct dimensions and color histogram, suspect a Cat Map scramble.

## Concept

Apply the documented Arnold's Cat Map Image Descrambling (Nuit du Hack 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Arnold's Cat Map Image Descrambling (Nuit du Hack 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- but retains the correct dimensions and color histogram, suspect a Cat Map scramble.
- Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

## Tools

python, numpy

## Phases

### analysis: Recognize Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

but retains the correct dimensions and color histogram, suspect a Cat Map scramble.

### exploitation: Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

Apply the documented arnold's cat map image descrambling (nuit du hack 2017) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import numpy as np

img = np.array(Image.open('scrambled.png'))
N = img.shape[0]  # Must be square

def arnold_cat_map(image, n):
    """Apply Arnold's Cat Map transformation"""
    result = np.zeros_like(image)
    for x in range(n):
        for y in range(n):
            nx = (2*x + y) % n
            ny = (x + y) % n
            result[nx, ny] = image[x, y]
    return result

# Iterate until original image reappears (period depends on N)
current = img.copy()
for i in range(1, N * N):
    current = arnold_cat_map(current, N)
    Image.fromarray(current).save(f'.png')
    # Check if we've returned to original (or visually inspect)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#arnolds-cat-map-image-descrambling-nuit-du-hack-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
