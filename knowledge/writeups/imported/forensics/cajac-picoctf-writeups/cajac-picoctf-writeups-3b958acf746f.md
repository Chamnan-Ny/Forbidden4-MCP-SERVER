# m00nwalk2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63EA6EB0B1881319`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/m00nwalk2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/m00nwalk2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/28

## Concept

Challenge link: https://learn.cylabacademy.org/library/28

## Objective

Reproduce the documented solution for m00nwalk2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Decode the clues
- Get the flag

## Tools

file, steghide

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/28

**Expected:** Level: Hard
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JOON

Description:
Revisit the last transmission. We think this transmission contains a hidden message. 
There are also some clues clue 1, clue 2, clue 3.

Hints:
1. Use the clues to extract the another flag from the .wav file

### exploitation: Decode the clues

First we decode the clue wav-files. The resulting pictures is a bit hard to read but they contain: Clue1: Password hidden_stegosaurus Clue2: The quieter you are the more you can HEAR Clue3: Alan Eliasen the Future Boy Googling the last clue points to this Steganographic Decoder which uses the Steghide tool.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk2]
└─$ sstv -d clue1.wav -o clue1_result.png
[sstv] Searching for calibration header... Found!    
[sstv] Detected SSTV mode Martin 1
[sstv] Decoding image...                              [####################################################################################################] 100%
[sstv] Drawing image data...
[sstv] ...Done!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk2]
└─$ sstv -d clue2.wav -o clue2_result.png
[sstv] Searching for calibration header... Found!    
[sstv] Detected SSTV mode Scottie 2
[sstv] Decoding image...                              [####################################################################################################] 100%
[sstv] Drawing image data...
[sstv] ...Done!

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk2]
└─$ sstv -d clue3.wav -o clue3_result.png
[sstv] Searching for calibration header... Found!    
[sstv] Detected SSTV mode Mart

### flag_recovery: Get the flag

Lets run steghide with the password from clue #1. And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk2]
└─$ steghide extract -sf message.wav -p hidden_stegosaurus

wrote extracted data to "steganopayload12154.txt".

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk2]
└─$ cat steganopayload12154.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/m00nwalk2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/m00nwalk2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
