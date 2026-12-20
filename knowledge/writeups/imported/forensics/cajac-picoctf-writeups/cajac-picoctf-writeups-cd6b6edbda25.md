# Hidden in plainsight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DC0E1CC3AD420E3`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/524

## Concept

We start with some basic file analysis of the image. The Comment field look strange, like Base64-encoded) data. If we want to view the image, we can use feh or eog.

## Objective

Reproduce the documented solution for Hidden in plainsight and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Decode the comment
- Decode the comment (command 2)

## Tools

file, exiftool, steghide

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/524

**Expected:** Level: Easy
Points: 100
Tags: Forensics, picoMini by CMU-Africa, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
You’re given a seemingly ordinary JPG image. Something is tucked away out of sight inside the file. 
Your task is to discover the hidden payload and extract the flag.

Download the jpg image here.

Hints:
1. Download the jpg image and read its metadata

### analysis: Basic file analysis

We start with some basic file analysis of the image. The Comment field look strange, like Base64-encoded) data. If we want to view the image, we can use feh or eog.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ file img.jpg
img.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, comment: "c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9", baseline, precision 8, 640x640, components 3

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ exiftool img.jpg
ExifTool Version Number         : 13.50
File Name                       : img.jpg
Directory                       : .
File Size                       : 73 kB
File Modification Date/Time     : 2026:07:16 07:16:33+02:00
File Access Date/Time           : 2026:07:16 07:17:01+02:00
File Inode Change Date/Time     : 2026:07:16 07:16:33+02:00
File Permissions                : -rwxrwxrwx
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Comment                         : c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9
Image Width                     : 640
Image Height                    : 640
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 640x640
Megapixels                      : 0.410
```

### exploitation: Decode the comment

Let's extract and decode the comment. Ah, steghide was used to hide the flag. And the other data is likely an encoded password.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ exiftool -T -Comment img.jpg
c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ exiftool -T -Comment img.jpg | base64 -d
steghide:cEF6endvcmQ=
```

### exploitation: Decode the comment (command 2)

Let's extract and decode the comment. Ah, steghide was used to hide the flag. And the other data is likely an encoded password.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ exiftool -T -Comment img.jpg | base64 -d | cut -d ':' -f2
cEF6endvcmQ=

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ exiftool -T -Comment img.jpg | base64 -d | cut -d ':' -f2 | base64 -d
pAzzword
```

### flag_recovery: Get the flag

Finally, we extract the hidden message, i.e. the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ steghide extract -sf img.jpg -p pAzzword
wrote extracted data to "flag.txt".

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight]
└─$ cat flag.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Hidden_in_plainsight.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
