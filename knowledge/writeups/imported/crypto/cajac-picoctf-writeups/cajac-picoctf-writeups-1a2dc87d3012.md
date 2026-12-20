# The Numbers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11B72C132C3CBB28`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/The_Numbers.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/The_Numbers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/68

## Concept

Challenge link: https://learn.cylabacademy.org/library/68

## Objective

Reproduce the documented solution for The Numbers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Write a Python decoder
- Write a Python decoder (command 2)

## Tools

python, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/68

**Expected:** Level: Easy
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: PANDU

Description:
The numbers... what do they mean?

Hints:
1. The flag is in the format <REDACTED_FLAG>

### exploitation: Write a Python decoder

Alternatively, you can write a Python script to do the decoding. Then we make sure the script is executable and run it to get the flag. For additional information, please see the references below.

```python
#!/usr/bin/python

import string

ALPHABET = string.ascii_uppercase

enc_flag = "16 9 3 15 3 20 6 { 20 8 5 14 21 13 2 5 18 19 13 1 19 15 14 }".split()

flag = ''
for num in enc_flag:
    if num.isnumeric():
        flag += ALPHABET[int(num)-1]
    else:
        flag += num
print(flag)
```

### exploitation: Write a Python decoder (command 2)

Alternatively, you can write a Python script to do the decoding. Then we make sure the script is executable and run it to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/The_Numbers]
└─$ chmod +x decode.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/The_Numbers]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/The_Numbers.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/The_Numbers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
