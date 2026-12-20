# Geolocation and Media Analysis - Reflected and Mirrored Text Reading (UTCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE343FC55A265D6F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#reflected-and-mirrored-text-reading-utctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(W3W3): Text visible in the image is reflected/mirrored (e.g., sign reflected in water or glass). Must read the text in reverse to identify the location.

## Concept

Apply the documented Reflected and Mirrored Text Reading (UTCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Reflected and Mirrored Text Reading (UTCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (W3W3): Text visible in the image is reflected/mirrored (e.g., sign reflected in water or glass). Must read the text in reverse to identify the location.
- Reflected and Mirrored Text Reading (UTCTF 2026)

## Tools

python, strings

## Phases

### analysis: Recognize Reflected and Mirrored Text Reading (UTCTF 2026)

(W3W3): Text visible in the image is reflected/mirrored (e.g., sign reflected in water or glass). Must read the text in reverse to identify the location.

### exploitation: Reflected and Mirrored Text Reading (UTCTF 2026)

Apply the documented reflected and mirrored text reading (utctf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** # Search with wildcards/partial terms
"Aguas de Lind"           # Quoted partial match
"Aguas de Lind" city      # Add context keyword
"Aguas de Lind*" brazil   # Add country if identifiable from image

### analysis: Reflected and Mirrored Text Reading (UTCTF 2026) (implementation 2)

Apply the documented reflected and mirrored text reading (utctf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Flip image horizontally with ImageMagick
convert input.jpg -flop flipped.jpg

# Or with Python/PIL
python3 -c "
from PIL import Image
img = Image.open('input.jpg')
img.transpose(Image.FLIP_LEFT_RIGHT).save('flipped.jpg')
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#reflected-and-mirrored-text-reading-utctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
