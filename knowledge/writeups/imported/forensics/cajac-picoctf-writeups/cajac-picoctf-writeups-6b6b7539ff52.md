# What Lies Within

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FA6B58346FDC5A0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/What_Lies_Within.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/What_Lies_Within.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/74

## Concept

Challenge link: https://learn.cylabacademy.org/library/74

## Objective

Reproduce the documented solution for What Lies Within and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Using zsteg

## Tools

file, zsteg

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/74

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JULIO/DANNY
 
Description:
There's something in the building. Can you retrieve the flag?

Hints:
1. There is data encoded somewhere... there might be an online decoder.

### analysis: Using zsteg

We can also use zsteg to solve this. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/What_Lies_Within]
└─$ zsteg buildings.png
b1,r,lsb,xy         .. text: "^5>R5YZrG"
b1,rgb,lsb,xy       .. text: "<REDACTED_FLAG>"        <----- Here
b1,abgr,msb,xy      .. file: PGP Secret Sub-key -
b2,b,lsb,xy         .. text: "XuH}p#8Iy="
b3,abgr,msb,xy      .. text: "t@Wp-_tH_v\r"
b4,r,lsb,xy         .. text: "fdD\"\"\"\" "
b4,r,msb,xy         .. text: "%Q#gpSv0c05"
b4,g,lsb,xy         .. text: "fDfffDD\"\""
b4,g,msb,xy         .. text: "f\"fff\"\"DD"
b4,b,lsb,xy         .. text: "\"$BDDDDf"
b4,b,msb,xy         .. text: "wwBDDDfUU53w"
b4,rgb,msb,xy       .. text: "dUcv%F#A`"
b4,bgr,msb,xy       .. text: " V\"c7Ga4"
b4,abgr,msb,xy      .. text: "gOC_$_@o"
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/What_Lies_Within.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/What_Lies_Within.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
