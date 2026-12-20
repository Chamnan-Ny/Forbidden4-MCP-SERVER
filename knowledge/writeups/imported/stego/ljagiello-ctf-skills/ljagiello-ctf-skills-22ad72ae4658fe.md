# CTF Forensics - Image Steganography - Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60BC7B5500893299`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#nested-resize-qr-overlay-at-survivor-pixels-seccon-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge PNG decodes to two different QR codes depending on how many times it is scaled down with nearest-neighbor interpolation (500 → 250 → 100 → 50). Track which source pixels survive every reduction: for a 10× chain with PIL.Image.resize(size, Image.NEAREST), survivors sit at indices (10i+7, 10j+7). Overlay a second QR at exactly those positions so it only emerges after the chained resize.

## Concept

Apply the documented Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge PNG decodes to two different QR codes depending on how many times it is scaled down with nearest-neighbor interpolation (500 → 250 → 100 → 50). Track which source pixels
- Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

## Tools

python

## Phases

### analysis: Recognize Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

Challenge PNG decodes to two different QR codes depending on how many times it is scaled down with nearest-neighbor interpolation (500 → 250 → 100 → 50). Track which source pixels survive every reduction: for a 10× chain with PIL.Image.resize(size, Image.NEAREST), survivors sit at indices (10i+7, 10j+7). Overlay a second QR at exactly those positions so it only emerges after the chained resize.

### exploitation: Nested-Resize QR Overlay at Survivor Pixels (SECCON 2018)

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

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#nested-resize-qr-overlay-at-survivor-pixels-seccon-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
