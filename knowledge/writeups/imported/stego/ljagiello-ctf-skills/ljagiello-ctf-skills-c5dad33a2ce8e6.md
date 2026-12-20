# CTF Forensics - Image Steganography - JPEG Slack Space Steganography (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3C3546EFDA39620`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-slack-space-steganography-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

JPEG compression pads images to 8x8 pixel block boundaries. Data hidden in the padding pixels beyond the visible image dimensions:

## Concept

Apply the documented JPEG Slack Space Steganography (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented JPEG Slack Space Steganography (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- JPEG compression pads images to 8x8 pixel block boundaries. Data hidden in the padding pixels beyond the visible image dimensions:
- JPEG Slack Space Steganography (BSidesSF 2025)

## Tools

python

## Phases

### analysis: Recognize JPEG Slack Space Steganography (BSidesSF 2025)

JPEG compression pads images to 8x8 pixel block boundaries. Data hidden in the padding pixels beyond the visible image dimensions:

### exploitation: JPEG Slack Space Steganography (BSidesSF 2025)

Apply the documented jpeg slack space steganography (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```bash
# Extend image to see slack pixels
python3 jpeg_uncrop.py input.jpg --width 256 --height 200
# Or use ImageMagick to force full decode
magick input.jpg -define jpeg:size=256x200 extended.png
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-slack-space-steganography-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
