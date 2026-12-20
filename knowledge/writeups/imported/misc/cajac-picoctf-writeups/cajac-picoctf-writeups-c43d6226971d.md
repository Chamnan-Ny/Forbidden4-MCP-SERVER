# Glitch Cat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFAB1F3A1AFBCD98`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/Glitch_Cat.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Glitch_Cat.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/242

## Concept

Challenge link: https://learn.cylabacademy.org/library/242

## Objective

Reproduce the documented solution for Glitch Cat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

netcat, python, strings

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/242

**Expected:** Level: Easy
Points: 30
Tags: Beginner picoMini 2022, General Skills, nc, shell, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Our flag printing service has started glitching!

$ nc saturn.picoctf.net 50363

Hints:
1. ASCII is one of the most common encodings used in programming
2. We know that the glitch output is valid Python, somehow!
3. Press Ctrl and c on your keyboard to close your connection and return to the command prompt.

### exploitation: Solution

Connect to the flag printing service with netcat The first part of the flag looks correct, but the last part looks rather like python code. Let's try to execute it And we get the complete flag (but redacted here). The plus operator can also "add" strings together. This is called concatenation. The chr function returns the ASCII-character of the value. Numbers preceded with '0x' are in hexadecimal. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Glitch_Cat]
└─$ nc saturn.picoctf.net 50363
'<REDACTED_FLAG>'
```

**Expected:** returns the ASCII-character of the value.

### exploitation: Solution (command 2)

Connect to the flag printing service with netcat The first part of the flag looks correct, but the last part looks rather like python code. Let's try to execute it And we get the complete flag (but redacted here). The plus operator can also "add" strings together. This is called concatenation. The chr function returns the ASCII-character of the value. Numbers preceded with '0x' are in hexadecimal. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Glitch_Cat]
└─$ python -c "print('<REDACTED_FLAG>')"
<REDACTED_FLAG>
```

**Expected:** returns the ASCII-character of the value.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/Glitch_Cat.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Glitch_Cat.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
