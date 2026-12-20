# CSAW QUALS 2015: keep-calm-and-ctf-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5DBF1EE8FB28A82`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/forensics/keep-calm-and-ctf-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/keep-calm-and-ctf-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by polym We are given a jpg: Applying exiftool (or strings), we see the flag h1d1ng_in_4lm0st_pla1n_sigh7 in the Copyright exif field:

## Concept

by polym We are given a jpg: Applying exiftool (or strings), we see the flag h1d1ng_in_4lm0st_pla1n_sigh7 in the Copyright exif field:

## Objective

Reproduce the documented solution for CSAW QUALS 2015: keep-calm-and-ctf-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file, exiftool

## Phases

### analysis: Write-up

by polym We are given a jpg: Applying exiftool (or strings), we see the flag h1d1ng_in_4lm0st_pla1n_sigh7 in the Copyright exif field:

```bash
exiftool img.jpg
ExifTool Version Number         : 9.99
File Name                       : img.jpg
Directory                       : .
File Size                       : 92 kB
File Modification Date/Time     : 2015:12:21 19:54:04+01:00
File Access Date/Time           : 2015:12:21 19:55:06+01:00
File Inode Change Date/Time     : 2015:12:21 19:54:04+01:00
File Permissions                : rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
X Resolution                    : 72
Y Resolution                    : 72
Exif Byte Order                 : Big-endian (Motorola, MM)
Resolution Unit                 : inches
Y Cb Cr Positioning             : Centered
Copyright                       : h1d1ng_in_4lm0st_pla1n_sigh7
Image Width                     : 600
Image Height                    : 700
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 600x700
Megapixels                      : 0.420
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/forensics/keep-calm-and-ctf-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/keep-calm-and-ctf-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
