# PNG2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17724D8F8223EFE1`
> Repository: apoirrier/CTFs-writeups
> Original path: UTCTF2020/PNG2.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/PNG2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** UTCTF 2020
**Difficulty:** 

## Description

In an effort to get rid of all of the bloat in the .png format, I'm proud to announce .PNG2! The first pixel is #7F7F7F, can you get the rest of the image? Attached is a .png2 file.

## Concept

Reproduce the documented solution for PNG2 and recover the flag.

## Objective

Reproduce the documented solution for PNG2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Reading the hexdump of the file: We can see that this is a raw image of width = 0x5cf and height = 0x288. Using hexdump to extract raw data, this Python script recovers the file as a png: Flag:

```python
from PIL import Image
import numpy as np

w, h = 0x5cf, 0x288
data = np.zeros((h, w, 3), dtype=np.uint8)
i, j, c = 0, 0, 0

def add_pixel(v):
    global i
    global j
    global c
    global data

    if j == h:
        return
    data[j][i][c] = int(v, 16)
    c += 1
    if c == 3:
        c = 0
        i += 1
        if i == w:
            i = 0
            j += 1

add_pixel('7f')
add_pixel('7f')
add_pixel('7f')
with open('pic_dump', "r") as f:
    for l in f:
        split = l[:len(l)-1].split(' ')
        for b in split:
            if len(b) == 4:
                add_pixel(b[2:])
                add_pixel(b[:2])

img = Image.fromarray(data, 'RGB')
img.save('pic.png')
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `UTCTF2020/PNG2.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/PNG2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
