# Challenge 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA60D3321EA16E47`
> Repository: Dvd848/CTFs
> Original path: 2020_Hoshen_NewYear/Challenge2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen_NewYear/Challenge2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020 Hoshen NewYear
**Difficulty:** 

## Description

In the previous challenge, we found a RAR file hidden inside a JPEG file, time to try and extract it: Looks like it's password-protected. Can we crack the password using John the Ripper? Looks like the password is Password!. Let's use it to extract the archive: We got a PNG file.

## Concept

In the previous challenge, we found a RAR file hidden inside a JPEG file, time to try and extract it: Looks like it's password-protected. Can we crack the password using John the Ripper? Looks like the password is Password!. Let's use it to extract the archive: We got a PNG file.

## Objective

Reproduce the documented solution for Challenge 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# unrar x 2F668.rar

UNRAR 5.50 freeware      Copyright (c) 1993-2017 Alexander Roshal

Enter password (will not be echoed) for 2F668.rar:

Program aborted
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# rar2john 2F668.rar
2F668.rar:$rar5$16$579d4072e134154ad96dc406a4c79a2a$15$b3e6f0509aad72672c4704a6ecde25f2$8$79fbf0734b305be8
root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# rar2john 2F668.rar > rar.john

root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# ~/utils/john/run/john rar.john --wordlist=/root/utils/dictionaries/rockyou.txt
Using default input encoding: UTF-8
Loaded 1 password hash (RAR5 [PBKDF2-SHA256 256/256 AVX2 8x])
Cost 1 (iteration count) is 32768 for all loaded hashes
Warning: OpenMP is disabled; a non-OpenMP build may be faster
Press 'q' or Ctrl-C to abort, almost any other key for status
Password!        (2F668.rar)
1g 0:00:02:49 DONE (2020-09-17 21:16) 0.005889g/s 267.2p/s 267.2c/s 267.2C/s SEXYLOVE..LAURITA
Use the "--show" option to display all of the cracked passwords reliably
Session completed
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# unrar x -pPassword! 2F668.rar

UNRAR 5.50 freeware      Copyright (c) 1993-2017 Alexander Roshal

Extracting from 2F668.rar

Extracting  Payload.png                                               OK
All OK
root@kali:/media/sf_CTFs/hoshen/1/_Sukkah.jpg.extracted# file Payload.png
Payload.png: PNG image data, 2100 x 1575, 8-bit colormap, non-interlaced
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Hoshen_NewYear/Challenge2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen_NewYear/Challenge2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
