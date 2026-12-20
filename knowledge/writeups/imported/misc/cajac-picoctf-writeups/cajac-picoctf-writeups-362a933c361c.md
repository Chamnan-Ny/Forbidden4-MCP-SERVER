# fixme1.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FDE18EEF43E8F0D`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/fixme1.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/fixme1.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/240

## Concept

Challenge link: https://learn.cylabacademy.org/library/240

## Objective

Reproduce the documented solution for fixme1.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/240

**Expected:** Level: Easy
Points: 25
Tags: Beginner picoMini 2022, General Skills, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Fix the syntax error in this Python script to print the flag.

Download Python script

Hints:
1. Indentation is very meaningful in Python
2. To view the file in the webshell, do: $ nano fixme1.py
3. To exit nano, press Ctrl and x and follow the on-screen prompts.
4. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Try running the script and see what happens Python uses indentation to indicate what lines of code are included in blocks of code. The indentation consists of spaces or tabs. You can choose either but you cannot mix in the same script. Lets look at lines of code around line 20 The print statement is indented but shouldn't be. Remove the spaces before print and save the script. Then try to run the script again For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme1.py]
└─$ python fixme1.py
  File "/mnt/hgfs/CTFs/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme1.py/fixme1.py", line 20
    print('That is correct! Here\'s your flag: ' + flag)
IndentationError: unexpected indent
```

### exploitation: Solution (command 2)

Try running the script and see what happens Python uses indentation to indicate what lines of code are included in blocks of code. The indentation consists of spaces or tabs. You can choose either but you cannot mix in the same script. Lets look at lines of code around line 20 The print statement is indented but shouldn't be. Remove the spaces before print and save the script. Then try to run the script again For additional information, please see the references below.

```python
flag_enc = chr(0x15) + chr(0x07) + chr(0x08) + chr(0x06) + chr(0x27) + chr(0x21) + chr(0x23) + chr(0x15) + chr(0x5a) + chr(0x07) + chr(0x00) + chr(0x46) + chr(0x0b) + chr(0x1a) + chr(0x5a) + chr(0x1d) + chr(0x1d) + chr(0x2a) + chr(0x06) + chr(0x1c) + chr(0x5a) + chr(0x5c) + chr(0x55) + chr(0x40) + chr(0x3a) + chr(0x5e) + chr(0x52) + chr(0x0c) + chr(0x01) + chr(0x42) + chr(0x57) + chr(0x59) + chr(0x0a) + chr(0x14)
  
flag = str_xor(flag_enc, 'enkidu')
  print('That is correct! Here\'s your flag: ' + flag)
```

### exploitation: Solution (command 3)

Try running the script and see what happens Python uses indentation to indicate what lines of code are included in blocks of code. The indentation consists of spaces or tabs. You can choose either but you cannot mix in the same script. Lets look at lines of code around line 20 The print statement is indented but shouldn't be. Remove the spaces before print and save the script. Then try to run the script again For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Fixme1.py]
└─$ python fixme1.py
That is correct! Here's your flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/fixme1.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/fixme1.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
