# tunn3l v1s10n

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A62FA57BF5D452C7`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/tunn3l_v1s10n.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/tunn3l_v1s10n.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/112

## Concept

Challenge link: https://learn.cylabacademy.org/library/112

## Objective

Reproduce the documented solution for tunn3l v1s10n and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the file
- Analyse the file (command 2)
- Fixing the BMP header

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/112

**Expected:** Level: Medium
Points: 40
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY

Description:

We found this file. Recover the flag.
 
Hints:
1. Weird that it won't display right...

### analysis: Analyse the file

Let's start with checking the file type with file Hhm, not much help there. Let's check the first bytes with xxd After some research (a.k.a. Googling) I find that the magic bytes 0x42 0x4D is for a BMP image file. Now, we need to figure out what fields in the BMP header is corrupt and fix them.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/tunn3l_v1s10n]
└─$ file tunn3l_v1s10n
tunn3l_v1s10n: data
```

### analysis: Analyse the file (command 2)

Let's start with checking the file type with file Hhm, not much help there. Let's check the first bytes with xxd After some research (a.k.a. Googling) I find that the magic bytes 0x42 0x4D is for a BMP image file. Now, we need to figure out what fields in the BMP header is corrupt and fix them.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/tunn3l_v1s10n]
└─$ xxd -g 1 -l 48 tunn3l_v1s10n
00000000: 42 4d 8e 26 2c 00 00 00 00 00 ba d0 00 00 ba d0  BM.&,...........
00000010: 00 00 6e 04 00 00 32 01 00 00 01 00 18 00 00 00  ..n...2.........
00000020: 00 00 58 26 2c 00 25 16 00 00 25 16 00 00 00 00  ..X&,.%...%.....
```

### analysis: Fixing the BMP header

Fixing the header is made considerably easier with this help: A specification of the file format At least one known good file of the same format A tool which can parse the headers for you such as the 010 Editor with its binary templates Reading from the beginning of the header the following values seems corrupt/wrong: The offset on offset 0xA to 0xD, should be 36 00 00 00 instead of BA D0 00 00. Without additional headers the offset should be 0x36 or decimal 54. The header size on offset 0xE to

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/tunn3l_v1s10n]
└─$ xxd -g 1 -l 48 tunn3l_v1s10n.bmp
00000000: 42 4d 8e 26 2c 00 00 00 00 00 36 00 00 00 28 00  BM.&,.....6...(.
00000010: 00 00 6e 04 00 00 32 01 00 00 01 00 18 00 00 00  ..n...2.........
00000020: 00 00 58 26 2c 00 25 16 00 00 25 16 00 00 00 00  ..X&,.%...%.....
```

### analysis: Fixing the BMP header (command 2)

Fixing the header is made considerably easier with this help: A specification of the file format At least one known good file of the same format A tool which can parse the headers for you such as the 010 Editor with its binary templates Reading from the beginning of the header the following values seems corrupt/wrong: The offset on offset 0xA to 0xD, should be 36 00 00 00 instead of BA D0 00 00. Without additional headers the offset should be 0x36 or decimal 54. The header size on offset 0xE to

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/tunn3l_v1s10n]
└─$ file tunn3l_v1s10n.bmp
tunn3l_v1s10n.bmp: PC bitmap, Windows 3.x format, 1134 x 306 x 24, image size 2893400, resolution 5669 x 5669 px/m, cbSize 2893454, bits offset 54
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/tunn3l_v1s10n.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/tunn3l_v1s10n.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
