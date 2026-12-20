# Lets Warm Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D93EC44B26728B3C`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/Lets_Warm_Up.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Lets_Warm_Up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/22

## Concept

Challenge link: https://learn.cylabacademy.org/library/22

## Objective

Reproduce the documented solution for Lets Warm Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/22

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY TUNITIS

Description:
If I told you a word started with 0x70 in hexadecimal, what would it start with in ASCII?
 
Hints:
1. Submit your answer in our flag format. For example, if your answer was 'hello', 
   you would submit '<REDACTED_FLAG>' as the flag.

### exploitation: Solution

We can either manually lookup the answer is an ASCII table or use an interactive Python session to do the work for us with the chr function. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Lets_Warm_Up]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print('<REDACTED_FLAG>')
<REDACTED_FLAG>
>>> exit()
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/Lets_Warm_Up.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Lets_Warm_Up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
