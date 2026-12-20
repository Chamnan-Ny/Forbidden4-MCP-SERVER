# Reading Between the Eyes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D8482CE9F16291D`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Forensics/Reading Between the Eyes/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Forensics/Reading%20Between%20the%20Eyes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Stego-Saurus hid a message for you in this image, can you retreive it?

## Concept

Stego-Saurus hid a message for you in this image, can you retreive it?

## Objective

Reproduce the documented solution for Reading Between the Eyes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution:

## Tools

file, zsteg

## Phases

### exploitation: Solution

install zsteg run zsteg husky.png

Documented artifact:
b1,r,lsb,xy         .. text: "^5>c[rvyzrf@"
b1,rgb,lsb,xy       .. text: "<REDACTED_FLAG>"
b1,abgr,msb,xy      .. file: PGP\011Secret Sub-key -
b2,g,msb,xy         .. text: "ADTU@PEPA"
b2,rgb,lsb,xy       .. file: PGP\011Secret Sub-key -
b3,abgr,msb,xy      .. text: "t@Wv!Wt\tGtA"
b4,r,msb,xy         .. text: "0Tt7F3Saf"
b4,g,msb,xy         .. text: "2g'uV `3"
b4,b,lsb,xy         .. text: "##3\"TC%\"2f"
b4,b,msb,xy         .. text: " uvb&b@f!"
b4,rgb,lsb,xy       .. text: "1C5\"RdWD"
b4,rgb,msb,xy       .. text: "T E2d##B#VuQ`"
b4,bgr,lsb,xy       .. text: "A%2RTdGG"
b4,bgr,msb,xy       .. text: "EPD%4\"c\"#CUVqa "
b4,rgba,lsb,xy      .. text: "?5/%/d_tO"
b4,abgr,msb,xy      .. text: "EO%O#/c/2/C_e_q"

### exploitation: Solution:

We can use zsteg in order to recover the flag. zsteg is a tool to detect stegano-hidden data in PNGs & BMPs. The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/pico/Reading_Between_the_Eyes# zsteg husky.png
b1,r,lsb,xy         .. text: "^5>c[rvyzrf@"
b1,rgb,lsb,xy       .. text: "<REDACTED_FLAG>"
b1,abgr,msb,xy      .. file: PGP\011Secret Sub-key -
b2,g,msb,xy         .. text: "ADTU@PEPA"
b3,abgr,msb,xy      .. text: "t@Wv!Wt\tGtA"
b4,r,msb,xy         .. text: "0Tt7F3Saf"
b4,g,msb,xy         .. text: "2g'uV `3"
b4,b,lsb,xy         .. text: "##3\"TC%\"2f"
b4,b,msb,xy         .. text: " uvb&b@f!"
b4,rgb,lsb,xy       .. text: "1C5\"RdWD"
b4,rgb,msb,xy       .. text: "T E2d##B#VuQ`"
b4,bgr,lsb,xy       .. text: "A%2RTdGG"
b4,bgr,msb,xy       .. text: "EPD%4\"c\"#CUVqa "
b4,rgba,lsb,xy      .. text: "?5/%/d_tO"
b4,abgr,msb,xy      .. text: "EO%O#/c/2/C_e_q"
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Forensics/Reading Between the Eyes/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Forensics/Reading%20Between%20the%20Eyes/README.md
- Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/Reading%20Between%20the%20Eyes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
