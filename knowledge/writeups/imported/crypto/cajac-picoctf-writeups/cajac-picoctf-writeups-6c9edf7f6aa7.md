# Vigenere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-354212FAB43EA249`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/Vigenere.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/Vigenere.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/316 The message given looks like this There probably are more ways to solve this challenge, but here are two solutions.

## Concept

Challenge link: https://learn.cylabacademy.org/library/316 The message given looks like this There probably are more ways to solve this challenge, but here are two solutions.

## Objective

Reproduce the documented solution for Vigenere and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Python solution
- Python solution (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/316 The message given looks like this There probably are more ways to solve this challenge, but here are two solutions.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Can you decrypt this message?

Decrypt this message using this key "CYLAB".

Hints:
1. https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher
...
<REDACTED_FLAG>

### exploitation: Python solution

In addition, let's write a small Python script called solve.py to decode this Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

import string

cipher_text = "<REDACTED_FLAG>"
key = 'CYLAB'

universe = string.ascii_uppercase
uni_len = len(universe)

flag = ''
k_len = len(key)

i = 0
for c in cipher_text:
    if c.islower():
        txt_index = universe.index(c.upper())
        key_index = universe.index(key[i % k_len])
        i += 1
        flag += universe[(txt_index - key_index) % uni_len].lower()
    elif c.isupper():
        txt_index = universe.index(c)
        key_index = universe.index(key[i % k_len])
        i += 1
        flag += universe[(txt_index - key_index) % uni_len]
    else:
        flag += c    

print(flag)
```

### exploitation: Python solution (command 2)

In addition, let's write a small Python script called solve.py to decode this Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Vigenere]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Vigenere]
└─$ ./solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/Vigenere.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/Vigenere.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
