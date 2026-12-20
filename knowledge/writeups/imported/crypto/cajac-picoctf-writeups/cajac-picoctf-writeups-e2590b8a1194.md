# Pixelated

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B071A2B0A1FCDD64`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Cryptography/Pixelated.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Pixelated.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/100 There are several ways to solve this challenge and here are two of them.

## Concept

Challenge link: https://learn.cylabacademy.org/library/100 There are several ways to solve this challenge and here are two of them.

## Objective

Reproduce the documented solution for Pixelated and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Python Solution
- Python Solution (command 2)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/100 There are several ways to solve this challenge and here are two of them.

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2021, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SARA

Description:
I have these 2 images, can you make a flag out of them? 

scrambled1.png scrambled2.png

Hints:
1. https://en.wikipedia.org/wiki/Visual_cryptography
2. Think of different ways you can "stack" images

### exploitation: Python Solution

An alternative way to solve this challenge is to write a Python script with the help of the Python Imaging Library - Pillow and numpy Then we run the script to combine the images Finally, use eog or feh to view the flag.png image to get the flag. For additional information, please see the references below.

```python
#!/usr/bin/python

from PIL import Image
from numpy import array

image1 = Image.open('scrambled1.png')
image2 = Image.open('scrambled2.png')

# Convert to arrays
array1 = array(image1)
array2 = array(image2)

# Combine/add the images
result = array1 + array2

# Save the result
Image.fromarray(result).save('flag.png')
print("Result saved as flag.png")
```

### exploitation: Python Solution (command 2)

An alternative way to solve this challenge is to write a Python script with the help of the Python Imaging Library - Pillow and numpy Then we run the script to combine the images Finally, use eog or feh to view the flag.png image to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Cryptography/Pixelated]
└─$ ~/python_venvs/Pillow/bin/python pixelaated.py
Result saved as flag.png
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Cryptography/Pixelated.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Pixelated.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
