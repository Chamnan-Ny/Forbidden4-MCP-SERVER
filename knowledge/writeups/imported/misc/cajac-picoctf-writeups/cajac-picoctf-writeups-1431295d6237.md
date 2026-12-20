# fixme2.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33D91CE4078718D0`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/fixme2.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/fixme2.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/241

## Concept

Challenge link: https://learn.cylabacademy.org/library/241

## Objective

Reproduce the documented solution for fixme2.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/241

**Expected:** Level: Easy
Points: 25
Tags: Beginner picoMini 2022, General Skills, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Fix the syntax error in the Python script to print the flag.

Download Python script
 
Hints:
1. Are equality and assignment the same symbol?
2. To view the file in the webshell, do: $ nano fixme2.py
3. To exit nano, press Ctrl and x and follow the on-screen prompts.
4. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Try running the script and see what happens Python is kind enough to suggest possible solutions. Change the '=' to a '==' and save the script. '=' is the assigment operator and '==' is the equal comparison operator. Then try to run the script again For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme2.py]
└─$ python fixme2.py
  File "/mnt/hgfs/CTFs/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme2.py/fixme2.py", line 22
    if flag = "":
       ^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

### exploitation: Solution (command 2)

Try running the script and see what happens Python is kind enough to suggest possible solutions. Change the '=' to a '==' and save the script. '=' is the assigment operator and '==' is the equal comparison operator. Then try to run the script again For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme2.py]
└─$ python fixme2.py
That is correct! Here's your flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/fixme2.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/fixme2.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
