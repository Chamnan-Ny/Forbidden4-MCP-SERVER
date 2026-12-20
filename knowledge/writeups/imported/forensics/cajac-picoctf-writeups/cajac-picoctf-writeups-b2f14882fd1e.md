# CanYouSee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBE5E808C0A97BB8`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Forensics/CanYouSee.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/CanYouSee.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/408

## Concept

We start by unpacking the zip-file We have a JPEG-file. Use a tool such as eog of feh to view it on Linux. Next, we check for Exif metdata with exiftool The attribution URL data looks like it is base64-encoded.

## Objective

Reproduce the documented solution for CanYouSee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic analysis
- Unpacking and basic analysis (command 2)
- Get the flag

## Tools

file, exiftool

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/408

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2024, Forensics, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
How about some hide and seek?

Download this file here.

Hints:
1. How can you view the information about the picture?
2. If something isn't in the expected form, maybe it deserves attention?

### analysis: Unpacking and basic analysis

We start by unpacking the zip-file We have a JPEG-file. Use a tool such as eog of feh to view it on Linux. Next, we check for Exif metdata with exiftool The attribution URL data looks like it is base64-encoded.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/CanYouSee]
└─$ unzip unknown.zip
Archive:  unknown.zip
  inflating: ukn_reality.jpg

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/CanYouSee]
└─$ file ukn_reality.jpg
ukn_reality.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 4308x2875, components 3
```

### analysis: Unpacking and basic analysis (command 2)

We start by unpacking the zip-file We have a JPEG-file. Use a tool such as eog of feh to view it on Linux. Next, we check for Exif metdata with exiftool The attribution URL data looks like it is base64-encoded.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/CanYouSee]
└─$ exiftool ukn_reality.jpg
ExifTool Version Number         : 12.52
File Name                       : ukn_reality.jpg
Directory                       : .
File Size                       : 2.3 MB
File Modification Date/Time     : 2024:02:15 23:40:14+01:00
File Access Date/Time           : 2024:02:15 23:40:14+01:00
File Inode Change Date/Time     : 2024:02:15 23:40:14+01:00
File Permissions                : -rwxrwxrwx
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : inches
X Resolution                    : 72
Y Resolution                    : 72
XMP Toolkit                     : Image::ExifTool 11.88
Attribution URL                 : cGljb0NURntNRTc0RDQ3QV9ISUREM05fZGVjYTA2ZmJ9Cg==
Image Width                     : 4308
Image Height                    : 2875
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 4308x2875
Megapixels                      : 12.4
```

### flag_recovery: Get the flag

Finally, we use base64 to decode it and get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/CanYouSee]
└─$ echo "cGljb0NURntNRTc0RDQ3QV9ISUREM05fZGVjYTA2ZmJ9Cg==" | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Forensics/CanYouSee.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/CanYouSee.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
