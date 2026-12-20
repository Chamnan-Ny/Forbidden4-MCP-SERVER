# First Grep

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84B93A4A8312EA9D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/First_Grep.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/First_Grep.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/85

## Concept

Challenge link: https://learn.cylabacademy.org/library/85

## Objective

Reproduce the documented solution for First Grep and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/85

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX FULTON/DANNY TUNITIS

Description:
Can you find the flag in file? 

This would be really tedious to look through manually, something tells me there is a better way.
 
Hints:
1. grep tutorial

### exploitation: Solution

This is basically a very easy tutorial for grep. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/First_Grep]
└─$ grep picoCTF file
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/First_Grep.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/First_Grep.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
