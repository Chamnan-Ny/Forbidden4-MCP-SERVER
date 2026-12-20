# unpackme.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16B423B19E1A8852`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/unpackme.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/unpackme.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/314

## Concept

Challenge link: https://learn.cylabacademy.org/library/314

## Objective

Reproduce the documented solution for unpackme.py and recover the flag.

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

Challenge link: https://learn.cylabacademy.org/library/314

**Expected:** Level: Medium
Points: 300
Tags: picoCTF 2022, Reverse Engineering, packing
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you get the flag?
 
Reverse engineer this Python program.
 
Hints:
(None)

### exploitation: Solution

Let's start by looking at the Python source code given (with some empty lines removed) OK, so we have an encrypted payload that gets decrypted and then executed with the exec function. Let's run the script and see what happens Why not simply change the last exec(plain.decode()) to print(plain.decode()) and run the script again? Note, the flag is redacted below. And there is the flag. For additional information, please see the references below.

```python
import base64
from cryptography.fernet import Fernet

payload = b'gAAAAABiMD06eCisTWoohiYL5jHGdCte5LAviTFguZQSIyRLAWICJpmdrgxhdTB923h6eksddKpKH41I5-HGzI6xGF_7eb_1u0S2Phw2NvYGTF1KzE1-AU66FfIW6QXWnCpPHOS9CatNBuFXuyjEAx86Rld2E7GjvuKEOJJXx_GZE2JgAxnDmvcewoksfjVCCAwNqzixpUPKkIET2xmO4EsDqK4CUG8_JxP0HwSEzW4PH-hVpZrkyse4EodFPsjs7NVJF0hL1_8bP1TCiEEnFn7hCoTRRvlpYQ=='

key_str = 'correctstaplecorrectstaplecorrec'
key_base64 = base64.b64encode(key_str.encode())
f = Fernet(key_base64)
plain = f.decrypt(payload)
exec(plain.decode())
```

### exploitation: Solution (command 2)

Let's start by looking at the Python source code given (with some empty lines removed) OK, so we have an encrypted payload that gets decrypted and then executed with the exec function. Let's run the script and see what happens Why not simply change the last exec(plain.decode()) to print(plain.decode()) and run the script again? Note, the flag is redacted below. And there is the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/Unpackme.py]
└─$ python unpackme.flag.py
What's the password? test
That password is incorrect.
```

### exploitation: Solution (command 3)

Let's start by looking at the Python source code given (with some empty lines removed) OK, so we have an encrypted payload that gets decrypted and then executed with the exec function. Let's run the script and see what happens Why not simply change the last exec(plain.decode()) to print(plain.decode()) and run the script again? Note, the flag is redacted below. And there is the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/Unpackme.py]
└─$ python unpackme.flag.py

pw = input('What\'s the password? ')

if pw == 'batteryhorse':
  print('<REDACTED_FLAG>')
else:
  print('That password is incorrect.')
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/unpackme.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/unpackme.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
