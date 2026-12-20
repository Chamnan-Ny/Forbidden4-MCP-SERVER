# We lost the flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF695E06683F3F9B`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: forensics/we_lost_the_flag/we_lost_the_flag.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/we_lost_the_flag/we_lost_the_flag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

Players are given a corrupted file, lost.png, however, upon inspecting the magic bytes/header of the file with something like xxd lost.png | head -n 1 you will see that the magic bytes are not for a PNG, but rather a JPEG. To add some flare to this, the magic bytes are swapped further. You must correct the magic bytes to be the same as a JPEG file header. FF D8 FF E0 00 10 4A 46 49 46 00 01 Finally, you must change the file extension to .jpg to reveal the flag in the image.

## Concept

Players are given a corrupted file, lost.png, however, upon inspecting the magic bytes/header of the file with something like xxd lost.png | head -n 1 you will see that the magic bytes are not for a PNG, but rather a JPEG. To add some flare to this, the magic bytes are swapped further. You must correct the magic bytes to be the same as a JPEG file header. FF D8 FF E0 00 10 4A 46 49 46 00 01 Finally, you must change the file extension to .jpg to reveal the flag in the image.

## Objective

Reproduce the documented solution for We lost the flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Players are given a corrupted file, lost.png, however, upon inspecting the magic bytes/header of the file with something like xxd lost.png | head -n 1 you will see that the magic bytes are not for a PNG, but rather a JPEG. To add some flare to this, the magic bytes are swapped further. You must correct the magic bytes to be the same as a JPEG file header. FF D8 FF E0 00 10 4A 46 49 46 00 01 Finally, you must change the file extension to .jpg to reveal the flag in the image.

**Expected:** reveal the flag in the image.

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `forensics/we_lost_the_flag/we_lost_the_flag.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/we_lost_the_flag/we_lost_the_flag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
