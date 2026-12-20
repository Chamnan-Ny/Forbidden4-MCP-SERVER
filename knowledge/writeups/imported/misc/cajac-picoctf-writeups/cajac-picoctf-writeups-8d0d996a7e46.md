# Codebook

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C71830E9043D0DEA`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/Codebook.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Codebook.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/238

## Concept

Challenge link: https://learn.cylabacademy.org/library/238

## Objective

Reproduce the documented solution for Codebook and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/238

**Expected:** Level: Easy
Points: 20
Tags: Beginner picoMini 2022, General Skills, shell, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
  
Description:
Run the Python script code.py in the same directory as codebook.txt.

Download code.py
Download codebook.txt

Hints:
1. On the webshell, use ls to see if both files are in the directory you are in
2. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Most of the time you just make sure the script is executable and then run it But in this case that doesn't work. The reason for this is that the script doesn't contain a so called 'shebang' - a special comment specifying what kind of program/interpreter that should execute the script. It normally looks something like this #!/usr/bin/python3. Let's display the first lines of the script with head to verify this. Yes. the shebang is missing and we need to explicitly say that Python should run the s

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Codebook]
└─$ chmod +x code.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Codebook]
└─$ ./code.py
./code.py: 2: import: not found
./code.py: 3: import: not found
./code.py: 7: Syntax error: "(" unexpected
```

### exploitation: Solution (command 2)

Most of the time you just make sure the script is executable and then run it But in this case that doesn't work. The reason for this is that the script doesn't contain a so called 'shebang' - a special comment specifying what kind of program/interpreter that should execute the script. It normally looks something like this #!/usr/bin/python3. Let's display the first lines of the script with head to verify this. Yes. the shebang is missing and we need to explicitly say that Python should run the s

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Codebook]
└─$ head code.py

import random
import sys

def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
```

### exploitation: Solution (command 3)

Most of the time you just make sure the script is executable and then run it But in this case that doesn't work. The reason for this is that the script doesn't contain a so called 'shebang' - a special comment specifying what kind of program/interpreter that should execute the script. It normally looks something like this #!/usr/bin/python3. Let's display the first lines of the script with head to verify this. Yes. the shebang is missing and we need to explicitly say that Python should run the s

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Codebook]
└─$ python code.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/Codebook.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Codebook.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
