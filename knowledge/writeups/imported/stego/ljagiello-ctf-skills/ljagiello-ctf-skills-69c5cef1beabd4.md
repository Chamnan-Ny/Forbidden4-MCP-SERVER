# CTF Forensics - Advanced Steganography (Part 2) - Video Frame Averaging for Hidden Content (SECCON 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DD0EB9C1D1B0684`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#video-frame-averaging-for-hidden-content-seccon-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `video_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Extract content hidden across multiple video frames by temporal averaging:

## Concept

Apply the documented Video Frame Averaging for Hidden Content (SECCON 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Video Frame Averaging for Hidden Content (SECCON 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Extract content hidden across multiple video frames by temporal averaging:
- Video Frame Averaging for Hidden Content (SECCON 2015)

## Tools

python, numpy

## Phases

### analysis: Recognize Video Frame Averaging for Hidden Content (SECCON 2015)

Extract content hidden across multiple video frames by temporal averaging:

### exploitation: Video Frame Averaging for Hidden Content (SECCON 2015)

Apply the documented video frame averaging for hidden content (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np
from PIL import Image
import glob

frames = sorted(glob.glob('frames/*.png'))
N = len(frames)

# Accumulate frames as floating-point to preserve precision
acc = np.zeros(np.array(Image.open(frames[0])).shape, dtype=np.float64)
for f in frames:
    acc += np.array(Image.open(f), dtype=np.float64) / N

# Convert back to uint8
result = Image.fromarray(np.round(acc).astype(np.uint8))
result.save('averaged.png')
```

### analysis: Video Frame Averaging for Hidden Content (SECCON 2015) (implementation 2)

Apply the documented video frame averaging for hidden content (seccon 2015) technique with challenge-specific parameters and inspect the result.

```python
from PIL import ImageOps
enhanced = ImageOps.equalize(result.convert('L'))
enhanced.save('enhanced.png')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#video-frame-averaging-for-hidden-content-seccon-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
