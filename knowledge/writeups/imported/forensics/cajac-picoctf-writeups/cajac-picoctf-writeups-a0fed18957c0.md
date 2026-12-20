# Scan Surprise

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DD06ABE704F539B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Forensics/Scan_Surprise.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/Scan_Surprise.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/444

## Concept

We start by unpacking the zip-file We have a PNG-file which is a QR-code. Use a tool such as eog of feh to view it on Linux.

## Objective

Reproduce the documented solution for Scan Surprise and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic analysis
- Get the flag with zbar-tools

## Tools

file, john, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/444

**Expected:** Level: Easy
Points: 50
Tags: picoCTF 2024, Forensics, shell, browser_webshell_solvable, qr_code
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JEFFERY JOHN

Description:
I've gotten bored of handing out flags as text. Wouldn't it be cool if they were an image instead?

You can download the challenge files here:
challenge.zip

The same files are accessible via SSH here:
ssh -p 61129 ctf-player@atlas.picoctf.net
Using the password 83dcefb7. Accept the fingerprint with yes, and ls once connected to begin. 
Remember, in a shell, passwords are hidden!

Hints:
1. QR codes are a way of encoding data. While they're most known for storing URLs, 
   they can store other things too.
2. Mobile phones have included native QR code scanners in their cameras since version 8 (Oreo) and iOS 11
3. If you don't have access to a phone, you can also use zbar-tools to convert an image to text

### analysis: Unpacking and basic analysis

We start by unpacking the zip-file We have a PNG-file which is a QR-code. Use a tool such as eog of feh to view it on Linux.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Scan_Surprise]
└─$ unzip challenge.zip
Archive:  challenge.zip
   creating: home/ctf-player/drop-in/
 extracting: home/ctf-player/drop-in/flag.png

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Scan_Surprise]
└─$ cd home/ctf-player/drop-in

┌──(kali㉿kali)-[/mnt/…/Scan_Surprise/home/ctf-player/drop-in]
└─$ file flag.png
flag.png: PNG image data, 99 x 99, 1-bit colormap, non-interlaced
```

### flag_recovery: Get the flag with zbar-tools

Alternatively we can use the zbar-tools package as described in one of the hints. Use sudo apt install zbar-tools to install it if needed. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/Scan_Surprise/home/ctf-player/drop-in]
└─$ zbarimg flag.png
QR-Code:<REDACTED_FLAG>
scanned 1 barcode symbols from 1 images in 0.01 seconds
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Forensics/Scan_Surprise.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/Scan_Surprise.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
