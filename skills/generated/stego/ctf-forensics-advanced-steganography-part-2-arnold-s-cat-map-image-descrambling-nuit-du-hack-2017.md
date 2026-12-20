---
id: ctf-forensics-advanced-steganography-part-2-arnold-s-cat-map-image-descrambling-nuit-du-hack-2017
name: CTF Forensics - Advanced Steganography (Part 2) - Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)
description: but retains the correct dimensions and color histogram, suspect a Cat Map scramble.
category: stego
triggers: [arnold s cat map image descrambling nuit du hack 2017, general, steganography, ctf, forensics, advanced, part, arnold, cat, map]
tools: [python, numpy]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-1c39821e2be8ad
source_type: technique
version: 1.0.0
level: advanced
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Forensics - Advanced Steganography (Part 2) - Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-1c39821e2be8ad.json` (`TECH-86CBEFAE88E5CDA0`)
**Source validation:** `imported`

## When to use

- Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)
- general
- steganography

## Steps

### 1. Recognize Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

but retains the correct dimensions and color histogram, suspect a Cat Map scramble.

### 2. Arnold's Cat Map Image Descrambling (Nuit du Hack 2017)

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

## Placeholders to review

`PIL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
