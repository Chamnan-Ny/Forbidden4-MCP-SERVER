# You Cut Me Off

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D721432B0550C2E`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: you-cut-me-off-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/you-cut-me-off-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The PNG header declares a 492 × 382 image, with 8-bit RGBA pixels and no interlacing. Each row uses one filter byte followed by four bytes per pixel: The declared height accounts for 752,158 decompressed bytes. The concatenated IDAT data expands to 823,042 bytes, leaving 70,884 bytes: All 36 rows begin with filter type 0, so they are complete RGBA rows. The IHDR height is the only thing preventing an image viewer from showing them.

## Concept

The PNG header declares a 492 × 382 image, with 8-bit RGBA pixels and no interlacing. Each row uses one filter byte followed by four bytes per pixel: The declared height accounts for 752,158 decompressed bytes. The concatenated IDAT data expands to 823,042 bytes, leaving 70,884 bytes: All 36 rows begin with filter type 0, so they are complete RGBA rows. The IHDR height is the only thing preventing an image viewer from showing them.

## Objective

Reproduce the documented solution for You Cut Me Off and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Checking the image dimensions
- Reproducing the result
- Result

## Tools

python

## Phases

### analysis: Checking the image dimensions

The PNG header declares a 492 × 382 image, with 8-bit RGBA pixels and no interlacing. Each row uses one filter byte followed by four bytes per pixel: The declared height accounts for 752,158 decompressed bytes. The concatenated IDAT data expands to 823,042 bytes, leaving 70,884 bytes: All 36 rows begin with filter type 0, so they are complete RGBA rows. The IHDR height is the only thing preventing an image viewer from showing them.

**Expected:** 1 + (492 × 4) = 1,969 bytes per row
...
823,042 − 752,158 = 70,884
70,884 ÷ 1,969 = 36 extra rows

### analysis: Reproducing the result

Run the included script with Python 3.10 or newer from this directory. It uses only the standard library: The script writes challenge/hereyougo_unclipped.png and reports the recovered dimensions. Open that image to read the flag in the input bar.

```bash
python solve.py
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `you-cut-me-off-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/you-cut-me-off-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
