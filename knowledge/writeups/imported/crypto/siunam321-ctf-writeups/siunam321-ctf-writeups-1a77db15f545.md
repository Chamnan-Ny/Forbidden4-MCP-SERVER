# Ancient

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3E7FA59385268AB`
> Repository: siunam321/CTF-Writeups
> Original path: Incognito-4.0/crypto/Ancient/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/crypto/Ancient/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Ancient and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, strings, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:00:30(HKT)]
└> file challenge.png
challenge.png: data
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)]
└> strings challenge.png
IHDR
iCCPICC profile
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:03:26(HKT)]
└> xxd challenge.png | head -n 1
00000000: 0000 0000 aa0a 1a0a 0000 000d 4948 4452  ............IHDR
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)]
└> strings challenge.png
IHDR
iCCPICC profile
[...]

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:05:08(HKT)]
└> file challenge.png
challenge.png: PNG image data, 400 x 170, 8-bit/color RGBA, non-interlaced
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)]
└> strings challenge.png
IHDR
iCCPICC profile
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Incognito-4.0/crypto/Ancient/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/crypto/Ancient/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
