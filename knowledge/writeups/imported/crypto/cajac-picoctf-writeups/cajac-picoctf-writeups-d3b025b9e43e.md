# HideToSee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4529620377968A6C`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Cryptography/HideToSee.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Cryptography/HideToSee.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/351

## Concept

Challenge link: https://learn.cylabacademy.org/library/351

## Objective

Reproduce the documented solution for HideToSee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Checking for metadata
- Checking for embedded strings
- Checking for embedded Zip-files

## Tools

strings, file, binwalk, exiftool, steghide, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/351

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SUNDAY JACOB NWANYIM

Description:
How about some hide and seek heh?

Look at this image here.

Hints:
1. Download the image and try to extract it.

### analysis: Checking for metadata

Checking for metadata with exiftool Nope, nothing of interest.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Cryptography\HideToSee>exiftool atbash.jpg
ExifTool Version Number         : 12.44
File Name                       : atbash.jpg
Directory                       : .
File Size                       : 51 kB
File Modification Date/Time     : 2023:07:19 07:38:06+02:00
File Access Date/Time           : 2023:07:19 07:38:33+02:00
File Creation Date/Time         : 2023:07:19 07:38:03+02:00
File Permissions                : -rw-rw-rw-
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Image Width                     : 465
Image Height                    : 455
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 465x455
Megapixels                      : 0.212
```

### analysis: Checking for embedded strings

Continue with checking for strings. In this case I'm using a Windows version of strings from Sysinternals. Nope, nothing of interest here either.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Cryptography\HideToSee>strings -n 8 atbash.jpg

Strings v2.53 - Search for ANSI and Unicode strings in binary images.
Copyright (C) 1999-2016 Mark Russinovich
Sysinternals - www.sysinternals.com

 , #&')*)
-0-(0%()(
((((((((((((((((((((((((((((((((((((((((((((((((((
%&'()*456789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
&'()*56789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
K+ #9=O_j
&~oc_$xb
o-X43(e#
Tpr:sYz_
me^sZ"$udv
4*Kzq_.x
TW2.M V
WzwdI^V<
<Mkmsw9U
h(&2[x/K
```

### analysis: Checking for embedded Zip-files

Now let's check for embedded Zip-files or other interesting files with binwalk Nope, fail again.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Cryptography/HideToSee]
└─$ binwalk atbash.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01
```

### analysis: Checking for hidden files

The previous check looked for "forensically" embedded/hidden files. This check looks for "steganography" hidden/embedded files with tools such as steghide. Let's use the 'extract' command in steghide and specifying the stegofile with -sf. Since we don't have any password just press enter when prompted. Yes, there is indeed a hidden file call encrypted.txt. Let's view it Ah, a flag most likely scrambled with the Atbash cipher.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Cryptography\HideToSee>steghide extract -sf atbash.jpg
Enter passphrase:
wrote extracted data to "encrypted.txt".
```

### analysis: Checking for hidden files (command 2)

The previous check looked for "forensically" embedded/hidden files. This check looks for "steganography" hidden/embedded files with tools such as steghide. Let's use the 'extract' command in steghide and specifying the stegofile with -sf. Since we don't have any password just press enter when prompted. Yes, there is indeed a hidden file call encrypted.txt. Let's view it Ah, a flag most likely scrambled with the Atbash cipher.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Cryptography\HideToSee>type encrypted.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Cryptography/HideToSee.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Cryptography/HideToSee.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
