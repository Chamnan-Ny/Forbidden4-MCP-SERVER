# Hack Dat Kiwi CTF 2015: Simple Stegano

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-965F9CD9A4DEED42`
> Repository: ctfs/write-ups-2015
> Original path: hack-dat-kiwi-ctf-2015/stegano/simple-stegano/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hack-dat-kiwi-ctf-2015/stegano/simple-stegano/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hack Dat Kiwi CTF 2015
**Difficulty:** 

## Description

by polym We are given a PNG and a website that encodes a given string into the same troll picture. Using pixels.py, we determine differences in the pixel values between pictures. We choose pictures that contain the stringspassword1 (password1.png) and qassword0 (qassword0.png), because they differ at two bits in the string representations. Using bash's built-in process substitution, we can run a diff between the pixels values between both pictures (p2 is my alias for python2.7): Lets have a look at the output. This output means that one pixel value is set to 255 in password1.png and 254 in qassword0.png. The first letter in password1 (p) is represented in binary as 01110001, the first letter

## Concept

by polym We are given a PNG and a website that encodes a given string into the same troll picture. Using pixels.py, we determine differences in the pixel values between pictures. We choose pictures that contain the stringspassword1 (password1.png) and qassword0 (qassword0.png), because they differ at two bits in the string representations. Using bash's built-in process substitution, we can run a diff between the pixels values between both pictures (p2 is my alias for python2.7): Lets have a look at the output. This output means that one pixel value is set to 255 in password1.png and 254 in qassword0.png. The first letter in password1 (p) is represented in binary as 01110001, the first letter

## Objective

Reproduce the documented solution for Hack Dat Kiwi CTF 2015: Simple Stegano and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, strings

## Phases

### analysis: Write-up

by polym We are given a PNG and a website that encodes a given string into the same troll picture. Using pixels.py, we determine differences in the pixel values between pictures. We choose pictures that contain the stringspassword1 (password1.png) and qassword0 (qassword0.png), because they differ at two bits in the string representations. Using bash's built-in process substitution, we can run a diff between the pixels values between both pictures (p2 is my alias for python2.7): Lets have a look

```bash
+bash4.3$ diff <(p2 pixels.py password1.png) <(p2 pixels.py qassword0.png)
65286c65286
< 255
---
254
66673c66673
< 142
---
143
```

**Expected:** +bash4.3$ p2 getbinary.py the-troll.png | perl -lpe '$_=pack"B*",$_'
In cryptography, a key is a piece of information (a parameter) that determines the functional [...]
[...]
+bash4.3$ p2 getbinary.py the-troll.png | perl -lpe '$_=pack"B*",$_' | grep -Eoi 'the key is .*'
the key is tSJ9F4KY04VLXt7mw3mQhu1LBoE. For the production of small amounts of keying material, ordinary dice provide a good source of high quality randomness.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hack-dat-kiwi-ctf-2015/stegano/simple-stegano/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hack-dat-kiwi-ctf-2015/stegano/simple-stegano/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
