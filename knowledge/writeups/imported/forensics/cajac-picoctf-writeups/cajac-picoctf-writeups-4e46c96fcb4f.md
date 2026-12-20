# Flag in Flame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B806590E3821F4F3`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_CMU-Africa/Forensics/Flag_in_Flame.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/523

## Concept

We start with some basic file analysis of the log file. As hinted in the challenge description the data looks Base64-encoded. Let's decode it and check the result. We have a PNG-image.

## Objective

Reproduce the documented solution for Flag in Flame and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Basic file analysis (command 2)
- Extract the encoded message

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/523

**Expected:** Level: Easy
Points: 100
Tags: Forensics, picoMini by CMU-Africa, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Prince Niyonshuti N.

Description:
The SOC team discovered a suspiciously large log file after a recent breach. When they opened it, they found an enormous block of 
encoded text instead of typical logs. Could there be something hidden within? Your mission is to inspect the resulting file and 
reveal the real purpose of it. The team is relying on your skills to uncover any concealed information within this unusual log.

Download the encoded data here: Logs Data. 
Be prepared—the file is large, and examining it thoroughly is crucial.

Hints:
1. Use base64 to decode the data and generate the image file.

### analysis: Basic file analysis

We start with some basic file analysis of the log file. As hinted in the challenge description the data looks Base64-encoded. Let's decode it and check the result. We have a PNG-image.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ file logs.txt
logs.txt: ASCII text, with very long lines (65536), with no line terminators

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ wc -l logs.txt
0 logs.txt

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ xxd -l 128 logs.txt
00000000: 6956 424f 5277 304b 4767 6f41 4141 414e  iVBORw0KGgoAAAAN
00000010: 5355 6845 5567 4141 4134 4141 4141 5341  SUhEUgAAA4AAAASA
00000020: 4341 4941 4141 4168 3862 534f 4141 4541  CAIAAAAh8bSOAAEA
00000030: 4145 6c45 5156 5234 6e4f 7a39 3139 4d73  AElEQVR4nOz919Ms
00000040: 795a 556e 6950 334f 6359 2b49 464a 2b36  yZUniP3OcY+IFJ+6
00000050: 6f75 7157 4271 6f61 7574 4459 526d 4e36  ouqWBqoautDYRmN6
00000060: 656d 6661 5a6d 6c63 306d 6932 2b37 7850  emfaZmlc0mi2+7xP
00000070: 4e4a 4a2f 474a 2f34 5276 4a74 4835 646d  NJJ/GJ/4RvJtH5dm
```

### analysis: Basic file analysis (command 2)

We start with some basic file analysis of the log file. As hinted in the challenge description the data looks Base64-encoded. Let's decode it and check the result. We have a PNG-image.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ cat logs.txt| base64 -d | file -
/dev/stdin: PNG image data, 896 x 1152, 8-bit/color RGB, non-interlaced

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ cat logs.txt| base64 -d > decoded_image.png

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$
```

### exfiltration: Extract the encoded message

Let's see if we can OCR) the message instead. We will use tesseract. Install it with sudo apt install tesseract-ocr libtesseract-dev tesseract-ocr-eng if needed. Not perfect, but we have the message with some additional spaces and junk. We fix the rest manually.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ tesseract -l eng decoded_image.png hexmsg
Estimating resolution as 206

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ cat hexmsg.txt
~.
vbw
7

ge

ry
PNW

7069636F4354467B666F72656E736963735F 616E616C797369735F69735F61 6D617A696E675F65633139383466637D

KS

“
i
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ vi hexmsg.txt 

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ cat hexmsg.txt 
7069636F4354467B666F72656E736963735F616E616C797369735F69735F616D617A696E675F65633139383466637D

### flag_recovery: Get the flag

Finally, we decode the flag with xxd. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame]
└─$ cat hexmsg.txt | xxd -r -p
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_CMU-Africa/Forensics/Flag_in_Flame.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Flag_in_Flame.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
