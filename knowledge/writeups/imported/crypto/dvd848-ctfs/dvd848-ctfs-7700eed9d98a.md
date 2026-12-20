# Pixelated

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEC9FA9122A3C7B6`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Pixelated.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Pixelated.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

I have these 2 images, can you make a flag out of them? Two PNG files were attached.

## Concept

I have these 2 images, can you make a flag out of them? Two PNG files were attached.

## Objective

Reproduce the documented solution for Pixelated and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We receive two PNG files of 256x256, with what looks like random pixel values. Well, there's only so much we can do to combine them to something that will produce a flag. In this case, we had to add the different pixel values: The result image contained the flag: <REDACTED_FLAG>

```python
from PIL import Image
import numpy as np
import os

file_names = ["scrambled1.png", "scrambled2.png"]
img_data = [np.asarray(Image.open(f'{name}')) for name in file_names]

data = img_data[0].copy() + img_data[1].copy()

new_image = Image.fromarray(data)
new_image.save("out.png", "PNG")
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Pixelated.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Pixelated.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
