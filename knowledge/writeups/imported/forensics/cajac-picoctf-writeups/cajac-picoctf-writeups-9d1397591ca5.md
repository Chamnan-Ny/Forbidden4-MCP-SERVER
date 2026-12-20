# information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C72E47483FA91F1`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/information.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/information.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/186

## Concept

Challenge link: https://learn.cylabacademy.org/library/186

## Objective

Reproduce the documented solution for information and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Decode the flag

## Tools

strings, file, binwalk, exiftool, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/186

**Expected:** Level: Easy
Points: 10
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SUSIE

Description:
Files can always be changed in a secret way. 
Can you find the flag? cat.jpg
 
Hints:
1. Look at the details of the file
2. Make sure to submit the flag as <REDACTED_FLAG>

### exploitation: Solution

In steganography oriented forensics challenges there are a number of checks that are more or less "standard practice". These include: 1. Checking for metadata with ExifTool 2. Checking for embedded strings) 3. Checking for embedded Zip-files with tools such as Binwalk Let's start checking them one by one until we find the flag. First, check for metadata with exiftool Hhm, the licence information (cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9) looks suspicious. It is long, contains only letters an

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/information]
└─$ exiftool cat.jpg
ExifTool Version Number         : 12.52
File Name                       : cat.jpg
Directory                       : .
File Size                       : 878 kB
File Modification Date/Time     : 2022:04:17 04:35:09-04:00
File Access Date/Time           : 2023:08:04 13:52:19-04:00
File Inode Change Date/Time     : 2022:04:17 04:35:09-04:00
File Permissions                : -rwxrwxrwx
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.02
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Current IPTC Digest             : 7a78f3d9cfb1ce42ab5a3aa30573d617
Copyright Notice                : PicoCTF
Application Record Version      : 4
XMP Toolkit                     : Image::ExifTool 10.80
License                         : cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9
Rights                          : PicoCTF
Image Width                     : 2560
Image Height                    : 1598
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 2560x1598
Megapixels                      : 4.1
```

### flag_recovery: Decode the flag

To decode the flag we could use an online site such as CyberChef with the 'From Base64' recipe. Enter 'base64' in the Operations search bar, then drag and drop it to the Recipe. Copy the license data to the Input pane and press BAKE. Alternatively, you can use the base64 tool like this And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/information]
└─$ echo "cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9" | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/information.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/information.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
