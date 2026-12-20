---
id: ctf-forensics-image-steganography-nested-resize-qr-overlay-at-survivor-pixels-seccon-2018
name: CTF Forensics - Image Steganography - Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)
description: Challenge PNG decodes to two different QR codes depending on how many times it is scaled down with nearest-neighbor interpolation (500 → 250 → 100 → 50). Track which source pixels survive every reduction: for a 10× chain with PIL.Image.resize(size, Image.NEAREST), survivors sit at indices (10i+7, 10j+7). Overlay a second QR at exactly those positions so it only emerges after the chained resize.
category: stego
triggers: [nested-resize qr overlay at survivor pixels seccon 2018, general, steganography, ctf, forensics, image, nested-resize, overlay, survivor, pixels]
tools: [python]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-22ad72ae4658fe
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Forensics - Image Steganography - Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-22ad72ae4658fe.json` (`TECH-60BC7B5500893299`)
**Source validation:** `imported`

## When to use

- Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)
- general
- steganography

## Steps

### 1. Recognize Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

Challenge PNG decodes to two different QR codes depending on how many times it is scaled down with nearest-neighbor interpolation (500 → 250 → 100 → 50). Track which source pixels survive every reduction: for a 10× chain with PIL.Image.resize(size, Image.NEAREST), survivors sit at indices (10i+7, 10j+7). Overlay a second QR at exactly those positions so it only emerges after the chained resize.

### 2. Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

Apply the documented nested-resize qr overlay at survivor pixels (seccon 2018) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
big = Image.open('qr1.png')              # 500x500 visible QR
small = Image.open('qr2.png')            # 50x50 hidden QR
px = big.load()
sx = small.load()
for i in range(50):
    for j in range(50):
        px[10*i+7, 10*j+7] = sx[i, j]
big.save('trap.png')
```

## Placeholders to review

`PIL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
