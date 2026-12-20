# CTF Forensics - Image Steganography - JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31382B13901B058E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-thumbnail-pixel-to-text-mapping-ructf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

JPEG contains an embedded thumbnail where dark pixels map 1:1 to character positions in visible text on the main image.

## Concept

Apply the documented JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- JPEG contains an embedded thumbnail where dark pixels map 1:1 to character positions in visible text on the main image.
- JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013)

## Tools

python, exiftool

## Phases

### analysis: Recognize JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013)

JPEG contains an embedded thumbnail where dark pixels map 1:1 to character positions in visible text on the main image.

### exploitation: JPEG Thumbnail Pixel-to-Text Mapping (RuCTF 2013)

Apply the documented jpeg thumbnail pixel-to-text mapping (ructf 2013) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
# Extract thumbnail: exiftool -b -ThumbnailImage secret.jpg > thumb.jpg
thumb = Image.open('thumb.jpg')
text_lines = ["line1 of visible text...", "line2..."]  # OCR or type from photo
result = ''
for y in range(thumb.height):
    for x in range(thumb.width):
        r, g, b = thumb.getpixel((x, y))[:3]
        if r < 100 and g < 100 and b < 100:  # Dark pixel = selected char
            result += text_lines[y][x]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-thumbnail-pixel-to-text-mapping-ructf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
