# Random Noise (staganography)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88BD266463276AEF`
> Repository: p4-team/ctf
> Original path: 2018-03-18-backdoor-ctf/random_noise/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-18-backdoor-ctf/random_noise/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 2018 03 18 Backdoor CTF
**Difficulty:** 

## Description

Public 2018 03 18 backdoor ctf write-up for Random Noise (staganography).

## Concept

Public 2018 03 18 backdoor ctf write-up for Random Noise (staganography).

## Objective

Reproduce the documented solution for Random Noise (staganography) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, binwalk

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
┌[michal@Bobik] [/dev/ttys004] 
└[~/Desktop]> binwalk final.png 

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 799 x 397, 8-bit colormap, non-interlaced
821           0x335           Zlib compressed data, default compression
3360          0xD20           PNG image, 799 x 397, 8-bit/color RGBA, non-interlaced
3401          0xD49           Zlib compressed data, default compression

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Let's move on to the second picture:

We actually spent quite a while on this stage but finally came up with a good guess: let's sort the pixels by colors, if they in fact random the distribution should be quite equal, right?

Some weird anomalies, let's filter theese out in the original image:

Bingo!, it's [a morse](https://i.pinimg.com/originals/f8/9d/35/f89d3592cc9c024df2e003f0468e5c85.jpg)

`WSIYSWFGYLHVNAMXKSZHWUMG`

If we now decipher it using the vigenre password we get: `HEYYOUJUSTSAVEDNEO`

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-18-backdoor-ctf/random_noise/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-18-backdoor-ctf/random_noise/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
