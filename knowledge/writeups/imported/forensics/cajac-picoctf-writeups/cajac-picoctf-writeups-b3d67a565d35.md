# m00nwalk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF0AE6F26C89CF0B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/m00nwalk.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/m00nwalk.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/26

## Concept

Challenge link: https://learn.cylabacademy.org/library/26

## Objective

Reproduce the documented solution for m00nwalk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/26

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JOON

Description:
Decode this message from the moon.

Hints:
1. How did pictures from the moon landing get sent back to Earth?
2. What is the CMU mascot?, that might help select a RX option

### exploitation: Solution

After some googling I understood that this is SSTV (Slow-scan television) and there is a SSTV Deocoder available. After installing the decoder we run it like this. The program automatically detects the SSTV mode as Scottie 1 for us. Then we just view the resulting image. Rotate the picture twice and then you can see the flag more easily. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk]
└─$ eog moonwalk_result.png &
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/M00nwalk]
└─$ sstv -d message.wav -o moonwalk_result.png
[sstv] Searching for calibration header... Found!    
[sstv] Detected SSTV mode Scottie 1
[sstv] Decoding image...                              [####################################################################################################] 100%
[sstv] Drawing image data...
[sstv] ...Done!

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/m00nwalk.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/m00nwalk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
