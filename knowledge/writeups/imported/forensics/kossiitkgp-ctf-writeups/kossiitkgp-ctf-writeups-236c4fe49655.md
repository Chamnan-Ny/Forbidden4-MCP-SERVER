# tiny 10px

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5301FDCC9483A6E0`
> Repository: kossiitkgp/ctf-writeups
> Original path: WaniCTF_2024/forensics/tiny_10px/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/forensics/tiny_10px/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** WaniCTF 2024
**Difficulty:** 

## Description

!! I wasn't able to solve this challenge during the CTF !! For this challenge we were given the .jpg image Opening the image in GIMP throughs the following error Corrupt JPEG data: 41231 extraneous bytes before marker 0xd9 The only interesting info I found in the exiftool info was and binwalk didn't reveal anything obvious to me either

## Concept

!! I wasn't able to solve this challenge during the CTF !! For this challenge we were given the .jpg image Opening the image in GIMP throughs the following error Corrupt JPEG data: 41231 extraneous bytes before marker 0xd9 The only interesting info I found in the exiftool info was and binwalk didn't reveal anything obvious to me either

## Objective

Reproduce the documented solution for tiny 10px and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)

## Tools

binwalk, exiftool, cyberchef

## Phases

### analysis: Approach

!! I wasn't able to solve this challenge during the CTF !! For this challenge we were given the .jpg image Opening the image in GIMP throughs the following error Corrupt JPEG data: 41231 extraneous bytes before marker 0xd9 The only interesting info I found in the exiftool info was and binwalk didn't reveal anything obvious to me either

Documented artifact:
X Resolution                    : 72
Y Resolution                    : 72
Resolution Unit                 : inches

Displayed Units X               : inches
Displayed Units Y               : inches
Image Width                     : 10
Image Height                    : 10

### analysis: Approach (command 2)

!! I wasn't able to solve this challenge during the CTF !! For this challenge we were given the .jpg image Opening the image in GIMP throughs the following error Corrupt JPEG data: 41231 extraneous bytes before marker 0xd9 The only interesting info I found in the exiftool info was and binwalk didn't reveal anything obvious to me either

Documented artifact:
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, EXIF standard
12            0xC             TIFF image data, big-endian, offset of first image directory: 8
483           0x1E3           Copyright string: "Copyright (c) 1998 Hewlett-Packard Company"

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `WaniCTF_2024/forensics/tiny_10px/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/forensics/tiny_10px/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
