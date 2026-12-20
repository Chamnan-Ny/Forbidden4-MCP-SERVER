# T28 Fourier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E4CF0E7473EDAB0`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/RickAstley/T28_Fourier/FourierCheck.ipynb
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T28_Fourier/FourierCheck.ipynb
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for T28 Fourier.

## Concept

Reproduce the documented solution for T28 Fourier and recover the flag.

## Objective

Reproduce the documented solution for T28 Fourier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 2
- Part 2 (command 2)
- Part 2 (command 3)

## Tools

python

## Phases

### analysis: Part 2

Convert GIF to WAV

```python
from PIL import Image, ImageSequence

img = Image.open('rfx2.gif')
frames = np.array([np.array(frame.copy().convert('RGB').getdata(),dtype=np.uint8).reshape(frame.size[1],frame.size[0],3) for frame in ImageSequence.Iterator(img)])
```

### analysis: Part 2 (command 2)

Convert GIF to WAV

```python
plt.imshow(frames[100])
```

### analysis: Part 2 (command 3)

Convert GIF to WAV

```python
print("Size[0]", np.size(frames, 0))
print("Size[1]", np.size(frames, 1))
print("Size[2]", np.size(frames, 2))
print("Size[3]", np.size(frames, 3))
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/RickAstley/T28_Fourier/FourierCheck.ipynb`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T28_Fourier/FourierCheck.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
