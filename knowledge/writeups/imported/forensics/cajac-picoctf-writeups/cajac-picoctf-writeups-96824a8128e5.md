# hideme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0071A6A748EAA38`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Forensics/hideme.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Forensics/hideme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/350

## Concept

Challenge link: https://learn.cylabacademy.org/library/350

## Objective

Reproduce the documented solution for hideme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Checking for metadata
- Checking for embedded strings
- Checking for embedded Zip-files

## Tools

strings, file, binwalk, exiftool

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/350

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Forensics, steganography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: GEOFFREY NJOGU

Description:
Every file gets a flag.

The SOC analyst saw one image been sent back and forth between two people.  
They decided to investigate and found out that there was more than what meets the eye here.

Hints:
(None)

### analysis: Checking for metadata

Let's start by checking for metadata Hhm, we see that there is data embedded after the PNG-file, i.e. after the IEND chunk.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Forensics\hideme>exiftool flag.png
ExifTool Version Number         : 12.44
File Name                       : flag.png
Directory                       : .
File Size                       : 43 kB
File Modification Date/Time     : 2023:07:19 07:00:20+02:00
File Access Date/Time           : 2023:07:19 07:00:25+02:00
File Creation Date/Time         : 2023:07:19 07:00:17+02:00
File Permissions                : -rw-rw-rw-
File Type                       : PNG
File Type Extension             : png
MIME Type                       : image/png
Image Width                     : 512
Image Height                    : 504
Bit Depth                       : 8
Color Type                      : RGB with Alpha
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
Warning                         : [minor] Trailer data after PNG IEND chunk
Image Size                      : 512x504
Megapixels                      : 0.258
```

**Expected:** we see that there is data embedded after the PNG-file, i.

### analysis: Checking for embedded strings

Continue with checking for strings. In this case I'm using a Windows version of strings from Sysinternals. No flag here either but something that looks like file paths.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Forensics\hideme>strings -n 8 flag.png

Strings v2.53 - Search for ANSI and Unicode strings in binary images.
Copyright (C) 1999-2016 Mark Russinovich
Sysinternals - www.sysinternals.com

?bH2u.9n
N~cN.C/p
H@H5ES\h
B \GUO<W
E@d}iX^g
|3.8g3MyO
secret/UT
secret/flag.pngUT
secret/UT
secret/flag.pngUT
```

### analysis: Checking for embedded Zip-files

Now lets check for embedded Zip-files or other interesting files with binwalk Yes, there is an embedded zip-file and the file names matches what we saw earlier in the strings output. Extract the zip-file with binwalk -e flag.png. The extracted files will be written to a directory with the format of '_target-file-name.extracted'. Let's check it Ah, in the secrets subdirectory there is indeed a flag.png file.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Forensics/hideme]
└─$ binwalk flag.png

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 512 x 504, 8-bit/color RGBA, non-interlaced
41            0x29            Zlib compressed data, compressed
39739         0x9B3B          Zip archive data, at least v1.0 to extract, name: secret/
39804         0x9B7C          Zip archive data, at least v2.0 to extract, compressed size: 2876, uncompressed size: 3029, name: secret/flag.png
42915         0xA7A3          End of Zip archive, footer length: 22
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Forensics/hideme]
└─$ ls -la _flag.png.extracted 
total 46
drwxrwxrwx 1 root root     0 Jul 26 01:46 .
drwxrwxrwx 1 root root     0 Jul 26 01:46 ..
-rwxrwxrwx 1 root root     0 Jul 26 01:46 29
-rwxrwxrwx 1 root root 42896 Jul 26 01:46 29.zlib
-rwxrwxrwx 1 root root  3198 Jul 26 01:46 9B3B.zip
drwxrwxrwx 1 root root     0 Mar 15 22:01 secret

┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Forensics/hideme]
└─$ ls -la _flag.png.extracted/secret 
total 3
drwxrwxrwx 1 root root    0 Mar 15 22:01 .
drwxrwxrwx 1 root root    0 Jul 26 01:46 ..
-rwxrwxrwx 1 root root 3029 Mar 15 22:01 flag.png

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Forensics/hideme.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Forensics/hideme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
