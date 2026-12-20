# SECCON Quals CTF 2015: Steganography 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15AE029445CEF5B5`
> Repository: ctfs/write-ups-2015
> Original path: seccon-quals-ctf-2015/stegano/steganography-2/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/seccon-quals-ctf-2015/stegano/steganography-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Seccon Quals CTF 2015
**Difficulty:** 

## Description

by polym Inside the zip is a png that we check with pngcheck, exiftool and steganography tools such as stegsolve for any inconsistencies, hints or the flag itself. Neither exiftool nor any stego tool gives us any clue as to where the flag is. pngcheck gives us following output: The png is 4032px high and 3024px wide, but we can change these values, e.g. the height, to see if every data in the PNG is interpreted and not left out. So we open sunrise.png with any hexeditor (My preference is hexedit), look up the offset for the width and height of our png in this format specification and change it to a higher value (in hex): However, each chunk has a checksum/CRC to detect tampering/corruption a

## Concept

by polym Inside the zip is a png that we check with pngcheck, exiftool and steganography tools such as stegsolve for any inconsistencies, hints or the flag itself. Neither exiftool nor any stego tool gives us any clue as to where the flag is. pngcheck gives us following output: The png is 4032px high and 3024px wide, but we can change these values, e.g. the height, to see if every data in the PNG is interpreted and not left out. So we open sunrise.png with any hexeditor (My preference is hexedit), look up the offset for the width and height of our png in this format specification and change it to a higher value (in hex): However, each chunk has a checksum/CRC to detect tampering/corruption a

## Objective

Reproduce the documented solution for SECCON Quals CTF 2015: Steganography 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, exiftool, pngcheck

## Phases

### analysis: Write-up

by polym Inside the zip is a png that we check with pngcheck, exiftool and steganography tools such as stegsolve for any inconsistencies, hints or the flag itself. Neither exiftool nor any stego tool gives us any clue as to where the flag is. pngcheck gives us following output: The png is 4032px high and 3024px wide, but we can change these values, e.g. the height, to see if every data in the PNG is interpreted and not left out. So we open sunrise.png with any hexeditor (My preference is hexedit

```bash
+bash-4.3$ pngcheck sunrise.png
OK: sunrise.png (3024x4032, 32-bit RGB+alpha, non-interlaced, 77.0%).
```

**Expected:** gives us any clue as to where the flag is.

### analysis: Write-up (command 2)

by polym Inside the zip is a png that we check with pngcheck, exiftool and steganography tools such as stegsolve for any inconsistencies, hints or the flag itself. Neither exiftool nor any stego tool gives us any clue as to where the flag is. pngcheck gives us following output: The png is 4032px high and 3024px wide, but we can change these values, e.g. the height, to see if every data in the PNG is interpreted and not left out. So we open sunrise.png with any hexeditor (My preference is hexedit

```bash
+bash-4.3$ pngcheck sunrise.new.png
sunrise.new.png  CRC error in chunk IHDR (computed 318df665, expected a01b1a42)
ERROR: sunrise.new.png
```

**Expected:** gives us any clue as to where the flag is.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `seccon-quals-ctf-2015/stegano/steganography-2/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/seccon-quals-ctf-2015/stegano/steganography-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
