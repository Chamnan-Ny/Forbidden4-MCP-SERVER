# rotation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4820144B04EAB3B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Cryptography/rotation.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Cryptography/rotation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/373

## Concept

Challenge link: https://learn.cylabacademy.org/library/373

## Objective

Reproduce the documented solution for rotation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Python solution
- Python solution (command 2)

## Tools

python, file, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/373

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LOIC SHEMA
 
Description:
You will find the flag after decrypting this file

Download the encrypted flag here.

Hints:
1. Sometimes rotation is right

### exploitation: Python solution

Even though it takes a bit longer time it's more fun to write a small python script called solve.py to bruteforce the challenge. Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python

import string

alphabet = string.ascii_lowercase
alpha_len = len(alphabet)

def shift(cipher_text, key):
    result = ''
    for c in cipher_text:
        if c.islower():
            result += alphabet[(alphabet.index(c) + key) % alpha_len]
        elif c.isupper():
            result += alphabet[(alphabet.index(c.lower()) + key) % alpha_len].upper()
        else:
            result += c
    return result

# Read the encoded flag
with open("encrypted.txt", 'r') as fh:
    enc_flag = fh.read().strip()

for i in range(1, alpha_len+1):
    plain = shift(enc_flag, i)
    if ('picoCTF' in plain):
        print("ROT-%02d: %s" % (i, plain))
```

### exploitation: Python solution (command 2)

Even though it takes a bit longer time it's more fun to write a small python script called solve.py to bruteforce the challenge. Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Cryptography/rotation]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Cryptography/rotation]
└─$ ./solve.py
ROT-18: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Cryptography/rotation.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Cryptography/rotation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
