# Pragyan CTF 2015: Emma Watson

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F65577D092C18D56`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/stegano/emma_watson/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/emma_watson/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym We are given a picture of Emma Watson: We notice a stream of pixels in the first row of the picture and extract the information using carve.py and this.bmp: After that, we just decode this binary string to an ASCII string: The flag is The_beauty_of_paradise_is.

## Concept

by polym We are given a picture of Emma Watson: We notice a stream of pixels in the first row of the picture and extract the information using carve.py and this.bmp: After that, we just decode this binary string to an ASCII string: The flag is The_beauty_of_paradise_is.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Emma Watson and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by polym We are given a picture of Emma Watson: We notice a stream of pixels in the first row of the picture and extract the information using carve.py and this.bmp: After that, we just decode this binary string to an ASCII string: The flag is The_beauty_of_paradise_is.

```bash
python carve.py
010101000110100001100101010111110110001001100101011000010111010101110100011110010101111101101111011001100101111101110000011000010111001001100001011001000110100101110011011001010101111101101001011100110101010001101000011001010101111101100010011001010110000101110101011101000111100101011111011011110110011001011111011100000110000101110010011000010110010001101001011100110110010101011111011010010111001101010100011010000110010101011111011000100110010101100001011101010111
```

### analysis: Write-up (command 2)

by polym We are given a picture of Emma Watson: We notice a stream of pixels in the first row of the picture and extract the information using carve.py and this.bmp: After that, we just decode this binary string to an ASCII string: The flag is The_beauty_of_paradise_is.

```bash
python carve.py | perl -lpe '$_=pack"B*",$_'
The_beauty_of_paradise_isThe_beauty_of_paradise_isThe_beaup
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/stegano/emma_watson/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/emma_watson/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
