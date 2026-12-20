# School CTF 2015: run-the-image-400

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3AF1CB977DDD3705`
> Repository: ctfs/write-ups-2015
> Original path: school-ctf-2015/stegano/run-the-image-400/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/school-ctf-2015/stegano/run-the-image-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** School CTF 2015
**Difficulty:** 

## Description

by polym We are given a picture: The description hints that the picture cannot be run in DOS mode, but a part of it. This hints that there is an PE executable inside the jpeg, which we can detect with binwalk and extract with foremost: Running the resulting executable in any sandbox of our choice (e.g. malwr or anubis gives us the flag,aw3s0me_flag:

## Concept

by polym We are given a picture: The description hints that the picture cannot be run in DOS mode, but a part of it. This hints that there is an PE executable inside the jpeg, which we can detect with binwalk and extract with foremost: Running the resulting executable in any sandbox of our choice (e.g. malwr or anubis gives us the flag,aw3s0me_flag:

## Objective

Reproduce the documented solution for School CTF 2015: run-the-image-400 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

binwalk, foremost

## Phases

### analysis: Write-up

by polym We are given a picture: The description hints that the picture cannot be run in DOS mode, but a part of it. This hints that there is an PE executable inside the jpeg, which we can detect with binwalk and extract with foremost: Running the resulting executable in any sandbox of our choice (e.g. malwr or anubis gives us the flag,aw3s0me_flag:

```bash
+bash-4.3$ binwalk stegano2_d5e256930e8becd029ed32477365cd0270ca698a.jpeg | grep -v Zlib
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard  1.01
37079         0x90D7          Microsoft portable executable

+bash-4.3$ foremost stegano2_d5e256930e8becd029ed32477365cd0270ca698a.jpeg
Processing: stegano2_d5e256930e8becd029ed32477365cd0270ca698a.jpeg
|*|
+bash-4.3$ tree output/
output/
├── audit.txt
├── exe
│   └── 00000072.exe
└── jpg
    └── 00000000.jpg

    2 directories, 3 files
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `school-ctf-2015/stegano/run-the-image-400/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/school-ctf-2015/stegano/run-the-image-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
