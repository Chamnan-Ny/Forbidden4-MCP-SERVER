# strings it

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CF5105C158391B5`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/strings_it.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/strings_it.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/37

## Concept

Challenge link: https://learn.cylabacademy.org/library/37

## Objective

Reproduce the documented solution for strings it and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/37

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY TUNITIS

Description:
Can you find the flag in file without running it?

Hints:
1. strings

### exploitation: Solution

This is basically a tutorial to usage of strings and grep. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Strings_it]
└─$ strings -n 8 strings | grep picoCTF
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/strings_it.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/strings_it.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
