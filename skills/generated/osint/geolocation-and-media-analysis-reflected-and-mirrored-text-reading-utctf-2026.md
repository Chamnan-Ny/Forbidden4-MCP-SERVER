---
id: geolocation-and-media-analysis-reflected-and-mirrored-text-reading-utctf-2026
name: Geolocation and Media Analysis - Reflected and Mirrored Text Reading (UTCTF 2026)
description: (W3W3): Text visible in the image is reflected/mirrored (e.g., sign reflected in water or glass). Must read the text in reverse to identify the location.
category: osint
triggers: [reflected and mirrored text reading utctf 2026, general, osint, geolocation, media, analysis, reflected, mirrored, text, reading]
tools: [python, strings]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-geolocation-and-media-analysis-reflected-and-mirrored-text
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Geolocation and Media Analysis - Reflected and Mirrored Text Reading (UTCTF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-geolocation-and-media-analysis-reflected-and-mirrored-text.json` (`TECH-BE343FC55A265D6F`)
**Source validation:** `imported`

## When to use

- Reflected and Mirrored Text Reading (UTCTF 2026)
- general
- osint

## Steps

### 1. Recognize Reflected and Mirrored Text Reading (UTCTF 2026)

(W3W3): Text visible in the image is reflected/mirrored (e.g., sign reflected in water or glass). Must read the text in reverse to identify the location.

### 2. Reflected and Mirrored Text Reading (UTCTF 2026)

Apply the documented reflected and mirrored text reading (utctf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** # Search with wildcards/partial terms "Aguas de Lind" # Quoted partial match "Aguas de Lind" city # Add context keyword "Aguas de Lind*" brazil # Add country if identifiable from image

### 3. Reflected and Mirrored Text Reading (UTCTF 2026) (implementation 2)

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

## Placeholders to review

`PIL`, `FLIP_LEFT_RIGHT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
