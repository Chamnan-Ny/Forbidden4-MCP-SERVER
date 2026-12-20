# Behind Blue Eyes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0A03AEEF9013133`
> Repository: Dvd848/CTFs
> Original path: 2020_Matrix/Behind_Blue_Eyes.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Matrix/Behind_Blue_Eyes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** 2020 Matrix
**Difficulty:** 

## Description

Not everything meets the eye A zip file was attached.

## Concept

Not everything meets the eye A zip file was attached.

## Objective

Reproduce the documented solution for Behind Blue Eyes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, exiftool

## Phases

### exploitation: Solution

Let's unzip the archive: We get 12 images, all containing what seems to be the same blue eye. Studying the metadata, we see that there's some difference between different images: The Make seems suspicious, let's read it for all files:

```bash
root@kali:/media/sf_CTFs/matrix/BehindBlueEyes# unzip BehindBlueEyes.zip
Archive:  BehindBlueEyes.zip
  inflating: 0.jpeg
  inflating: 1.jpeg
  inflating: 10.jpeg
  inflating: 11.jpeg
  inflating: 2.jpeg
  inflating: 3.jpeg
  inflating: 4.jpeg
  inflating: 5.jpeg
  inflating: 6.jpeg
  inflating: 7.jpeg
  inflating: 8.jpeg
  inflating: 9.jpeg
```

### exploitation: Solution (command 2)

Let's unzip the archive: We get 12 images, all containing what seems to be the same blue eye. Studying the metadata, we see that there's some difference between different images: The Make seems suspicious, let's read it for all files:

```bash
root@kali:/media/sf_CTFs/matrix/BehindBlueEyes# diff <(exiftool 0.jpeg) <(exiftool 1.jpeg)
2c2
< File Name                       : 0.jpeg
---
File Name                       : 1.jpeg
16c16
< Make                            : F
---
Make                            : L
```

### exploitation: Solution (command 3)

Let's unzip the archive: We get 12 images, all containing what seems to be the same blue eye. Studying the metadata, we see that there's some difference between different images: The Make seems suspicious, let's read it for all files:

```bash
root@kali:/media/sf_CTFs/matrix/BehindBlueEyes# for i in {0..11}; do exiftool $i.jpeg | grep Make | awk '{ printf $3 }'; done && echo
FLAG_THE_WHO
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Matrix/Behind_Blue_Eyes.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Matrix/Behind_Blue_Eyes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
