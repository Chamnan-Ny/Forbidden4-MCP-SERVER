# Bases

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EDC6CECFBC770B2`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/Bases.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Bases.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/67

## Concept

Challenge link: https://learn.cylabacademy.org/library/67

## Objective

Reproduce the documented solution for Bases and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Use the base64 commandline tool
- Write a Python script
- Write a Python script (command 2)

## Tools

python, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/67

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY T

Description:
What does this bDNhcm5fdGgzX3IwcDM1 mean? 

I think it has something to do with bases.

Hints:
1. Submit your answer in our flag format. For example, if your answer was 'hello', 
   you would submit '<REDACTED_FLAG>' as the flag.

### analysis: Use the base64 commandline tool

Alternatively, you can use the base64 tool like this: Again, you need to add the '<REDACTED_FLAG>' parts to get the full flag.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Bases]
└─$ echo 'bDNhcm5fdGgzX3IwcDM1' | base64 -d
l3arn_
```

### analysis: Write a Python script

Of course, you can always write a Python script to decode it Then we make sure the script is executable and run it to get the flag. For additional information, please see the references below.

```python
#!/usr/bin/python

from base64 import b64decode

enc = 'bDNhcm5fdGgzX3IwcDM1'

decoded = b64decode(enc).decode()
print(f"<REDACTED_FLAG>")
```

### analysis: Write a Python script (command 2)

Of course, you can always write a Python script to decode it Then we make sure the script is executable and run it to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Bases]
└─$ chmod +x decode.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Bases]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/Bases.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Bases.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
