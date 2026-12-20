# transposition-trial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99545DD6D8B44459`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/transposition-trial.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/transposition-trial.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/312

## Concept

Challenge link: https://learn.cylabacademy.org/library/312

## Objective

Reproduce the documented solution for transposition-trial and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/312

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography, cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
Our data got corrupted on the way here. 
Luckily, nothing got replaced, but every block of 3 got scrambled around! 

The first word seems to be three letters long, maybe you can use that to recover the rest of the message.
Download the corrupted message here.

Hints:
1. Split the message up into blocks of 3 and see how the first block is scrambled

### exploitation: Solution

The message given looks like this It looks like in each block of three characters the first was shifted to the end of the block. Let's write a small Python script called solve.py to decode this Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

encrypted_msg = "heTfl g as <REDACTED_FLAG>2"

i = 0
flag = ""

while i < len(encrypted_msg):
    flag += encrypted_msg[i+2]
    flag += encrypted_msg[i]
    flag += encrypted_msg[i+1]
    i += 3

print(flag)
```

**Expected:** heTfl g as <REDACTED_FLAG>2

### exploitation: Solution (command 2)

The message given looks like this It looks like in each block of three characters the first was shifted to the end of the block. Let's write a small Python script called solve.py to decode this Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Transposition_trial]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Transposition_trial]
└─$ ./solve.py
The flag is <REDACTED_FLAG>
```

**Expected:** heTfl g as <REDACTED_FLAG>2

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/transposition-trial.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/transposition-trial.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
