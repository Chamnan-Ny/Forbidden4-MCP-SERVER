# DEFKTHON CTF: Miscellaneous 200

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2801DC71FE443498`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/misc-200/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/misc-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

The provided flag.txt file contains tuples of three comma-separated values on each line. This looks like an image with given RGB values. In total, there are 61366 lines: The dimensions of the image are dividers of this number, so possibly: 1, 2, 61, 122, 503, 1006, 30683, 61366. The most likely image size is 122×503px or 503×112px.

## Concept

The provided flag.txt file contains tuples of three comma-separated values on each line. This looks like an image with given RGB values. In total, there are 61366 lines: The dimensions of the image are dividers of this number, so possibly: 1, 2, 61, 122, 503, 1006, 30683, 61366. The most likely image size is 122×503px or 503×112px.

## Objective

Reproduce the documented solution for DEFKTHON CTF: Miscellaneous 200 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Solution 1: using PPM
- Solution 1: using PPM (command 2)
- Solution 2: using Python and PIL

## Tools

python, file

## Phases

### analysis: Write-up

The provided flag.txt file contains tuples of three comma-separated values on each line. This looks like an image with given RGB values. In total, there are 61366 lines: The dimensions of the image are dividers of this number, so possibly: 1, 2, 61, 122, 503, 1006, 30683, 61366. The most likely image size is 122×503px or 503×112px.

```bash
wc -l flag.txt
61366 flag.txt
```

### exploitation: Solution 1: using PPM

The easiest way to convert this text file into an image, is by converting it to the PPM format with the following header: …then followed by the contents of flag.txt, with any commas replaced by spaces. The result is flag.ppm. Let’s convert it to PNG, and flip + rotate it to make it easier to read: This results in the following image:

Documented artifact:
P3
122 503
255

**Expected:** The result is flag.

### exploitation: Solution 1: using PPM (command 2)

The easiest way to convert this text file into an image, is by converting it to the PPM format with the following header: …then followed by the contents of flag.txt, with any commas replaced by spaces. The result is flag.ppm. Let’s convert it to PNG, and flip + rotate it to make it easier to read: This results in the following image:

```bash
convert -flip -rotate 90 flag.ppm flag.png
```

**Expected:** The result is flag.

### exploitation: Solution 2: using Python and PIL

Using some string parsing and the Python Imaging Library (PIL), an image can be drawn pixel by pixel from the given RGB values. The dimensions were the tricky part, as using exact multiples overflowed the program, so using one set value for the width and a very high number for the height, the image was drawn well enough. The image, when cropped and flipped, shows the following:

```python
from PIL import Image
import numpy

pixels = open("flag.txt").read().split("\n")
del pixels[-1]

myPixelsArray = ()

for x in pixels:
  array = x.split(",")
  array = tuple([int(w) for w in array])
  myPixelsArray += array

myImage = Image.new("RGB", (122, 503))

myImage.putdata(myPixelsArray)

myImage.save("flag.jpg")
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/misc-200/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/misc-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
