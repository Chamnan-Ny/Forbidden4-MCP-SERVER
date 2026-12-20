# recover

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C3E19848E6E7AF3`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: forensics/thats-pietty-cool/recover.py
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/thats-pietty-cool/recover.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

Crop the image to 124 pixels across and 11 pixels down

## Concept

Crop the image to 124 pixels across and 11 pixels down

## Objective

Use the documented recover script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- recover
- forensics

## Phases

### analysis: Review the documented script

Crop the image to 124 pixels across and 11 pixels down

**Expected:** The script's inputs and assumptions match the target.

### exploitation: recover

Run the documented recover script with challenge-specific values.

```python
from PIL import Image

composite = Image.open('chall/runme.png')
composite_pixels = composite.load()

width = composite.width // 15
height = composite.height // 100

recovered = Image.new('RGB', (width, height))
recovered_pixels = recovered.load()

for i in range(width):
    for j in range(height):
        recovered_pixels[i, j] = composite_pixels[i * 15, j * 100]

# Crop the image to 124 pixels across and 11 pixels down
cropped = recovered.crop((0, 0, 124, 11))

cropped.show()
cropped.save('recovered.ppm')
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `forensics/thats-pietty-cool/recover.py`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/thats-pietty-cool/recover.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
