---
id: ctf-forensics-image-steganography-rgb-parity-steganography-break-in-2016
name: CTF Forensics - Image Steganography - RGB Parity Steganography (Break In 2016)
description: Hidden image encoded in the parity of pixel RGB sums. Sum R+G+B per pixel -- even sum = white, odd sum = black. Renders a binary bitmap containing the hidden message.
category: stego
triggers: [rgb parity steganography break in 2016, lsb_extraction, steganography, ctf, forensics, image, rgb, parity, break]
tools: [python]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-2d10b07515836d
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Forensics - Image Steganography - RGB Parity Steganography (Break In 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-2d10b07515836d.json` (`TECH-5EF7AD088055FF3E`)
**Source validation:** `imported`

## When to use

- RGB Parity Steganography (Break In 2016)
- lsb_extraction
- steganography

## Steps

### 1. Recognize RGB Parity Steganography (Break In 2016)

Hidden image encoded in the parity of pixel RGB sums. Sum R+G+B per pixel -- even sum = white, odd sum = black. Renders a binary bitmap containing the hidden message.

### 2. RGB Parity Steganography (Break In 2016)

Apply the documented rgb parity steganography (break in 2016) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
img = Image.open('image.png')
out = Image.new('1', img.size)
for x in range(img.width):
    for y in range(img.height):
        r, g, b = img.getpixel((x, y))[:3]
        out.putpixel((x, y), (r + g + b) % 2)
out.save('hidden.png')
```

## Placeholders to review

`PIL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
