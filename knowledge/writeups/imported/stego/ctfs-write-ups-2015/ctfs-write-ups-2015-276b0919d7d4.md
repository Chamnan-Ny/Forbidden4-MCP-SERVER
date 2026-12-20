# Graphics Interchange Format

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-50A1E30CA04ADBF0`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/steganography/Graphics Interchange Format/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/steganography/Graphics%20Interchange%20Format/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

Due to the name of the problem, the most logical thing to do was simply Google Graphics Interchange Format which would lead the user to the wikipedia page GIF. After reading a bit one would notice the header (38 39 61) and the terminating (3B) hex of a standart GIF. After consulting a trusty hex editor it was noticed everything was fine, and thus no modifications was done to the format in itself (joining files together, etc.). Despite the fact, a clear quirk can be seen at the end of the image, suggesting there is something within its bytes causing a sudden morph. If one was to start from the end of the files data upwards (as the quirk happens at the end of the GIF), between offset 000E8E70

## Concept

Due to the name of the problem, the most logical thing to do was simply Google Graphics Interchange Format which would lead the user to the wikipedia page GIF. After reading a bit one would notice the header (38 39 61) and the terminating (3B) hex of a standart GIF. After consulting a trusty hex editor it was noticed everything was fine, and thus no modifications was done to the format in itself (joining files together, etc.). Despite the fact, a clear quirk can be seen at the end of the image, suggesting there is something within its bytes causing a sudden morph. If one was to start from the end of the files data upwards (as the quirk happens at the end of the GIF), between offset 000E8E70

## Objective

Reproduce the documented solution for Graphics Interchange Format and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file

## Phases

### analysis: Writeup

Due to the name of the problem, the most logical thing to do was simply Google Graphics Interchange Format which would lead the user to the wikipedia page GIF. After reading a bit one would notice the header (38 39 61) and the terminating (3B) hex of a standart GIF. After consulting a trusty hex editor it was noticed everything was fine, and thus no modifications was done to the format in itself (joining files together, etc.). Despite the fact, a clear quirk can be seen at the end of the image,

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/steganography/Graphics Interchange Format/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/steganography/Graphics%20Interchange%20Format/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
