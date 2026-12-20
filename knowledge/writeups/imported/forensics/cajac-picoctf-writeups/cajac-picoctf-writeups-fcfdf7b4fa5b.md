# Enhance!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63F5039562562B84`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/Enhance.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Enhance.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/265

## Concept

Challenge link: https://learn.cylabacademy.org/library/265

## Objective

Reproduce the documented solution for Enhance! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/265

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Forensics, svg
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Download this image file and find the flag.

Hints:
(None)

### exploitation: Solution

Let's try the quick-and-dirty trick to just grep for the flag. Nope, not that easy... Studying the contents of the file more closely in a text editor we find that the flag is divided up in several tags. We could reconstruct the flag manually but let's not do that. All lines with flag contents contain the tag so lets grep for that to start with Then let's divide the lines with the > character as the delimiter with cut and only keep the second field (that is, everything to the right of it) Do that

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/Enhance]
└─$ grep picoCTF drawing.flag.svg
```

### exploitation: Solution (command 2)

Let's try the quick-and-dirty trick to just grep for the flag. Nope, not that easy... Studying the contents of the file more closely in a text editor we find that the flag is divided up in several tags. We could reconstruct the flag manually but let's not do that. All lines with flag contents contain the tag so lets grep for that to start with Then let's divide the lines with the > character as the delimiter with cut and only keep the second field (that is, everything to the right of it) Do that

Documented artifact:
p i c o <tspan
         sodipodi:role="line"

### exploitation: Solution (command 3)

Let's try the quick-and-dirty trick to just grep for the flag. Nope, not that easy... Studying the contents of the file more closely in a text editor we find that the flag is divided up in several tags. We could reconstruct the flag manually but let's not do that. All lines with flag contents contain the tag so lets grep for that to start with Then let's divide the lines with the > character as the delimiter with cut and only keep the second field (that is, everything to the right of it) Do that

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/Enhance]
└─$ grep '' drawing.flag.svg
         id="tspan3748">p i c o C T F { 3 n h 4 n c 3 d _ 2 4 3 7 4 6 7 5 }
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/Enhance.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Enhance.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
