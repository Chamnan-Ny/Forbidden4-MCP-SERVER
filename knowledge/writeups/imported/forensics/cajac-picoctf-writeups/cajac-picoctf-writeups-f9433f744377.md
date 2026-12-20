# extensions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE48114F5CB54DF0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/extensions.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/extensions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/52

## Concept

Challenge link: https://learn.cylabacademy.org/library/52

## Objective

Reproduce the documented solution for extensions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/52

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author:  SANJAY C/DANNY

Description:
This is a really weird text file TXT? Can you find the flag?

Hints:
1. How do operating systems know what kind of file it is? (It's not just the ending!
2. Make sure to submit the flag as <REDACTED_FLAG>

### exploitation: Solution

Let's start by checking the file with file. Ah, it's a PNG picture file, not a text file. To view the flag use a tool such as eog of feh. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Extensions]
└─$ file flag.txt
flag.txt: PNG image data, 1697 x 608, 8-bit/color RGB, non-interlaced
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/extensions.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/extensions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
