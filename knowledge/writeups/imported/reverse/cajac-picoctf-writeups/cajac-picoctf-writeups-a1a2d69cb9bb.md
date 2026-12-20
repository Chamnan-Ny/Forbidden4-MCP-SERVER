# patchme.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74B3C1253916791D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/patchme.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/patchme.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/287

## Concept

Challenge link: https://learn.cylabacademy.org/library/287

## Objective

Reproduce the documented solution for patchme.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Password Solution
- Password Solution (command 2)
- Patching Solution

## Tools

python, strings

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/287

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you get the flag?

Run this Python program in the same directory as this encrypted flag.

Hints:
(None)

### exploitation: Password Solution

Let's start by looking at the Python source code (with some empty lines removed) In the level_1_pw_check function we see a password comparision for some strings concatenated together. The plus operator just adds the strings together resulting in the string ak98-=90adfjhgj321sleuth9000. Use this as the password when running the script and you get the flag

```python
### THIS FUNCTION WILL NOT HELP YOU FIND THE FLAG --LT ########################
def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)        
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])
###############################################################################

flag_enc = open('flag.txt.enc', 'rb').read()

def level_1_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    if( user_pw == "ak98" + \
                   "-=90" + \
                   "adfjhgj321" + \
                   "sleuth9000"):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), "utilitarian")
        print(decryption)
        return
    print("That password is incorrect")

level_1_pw_check()
```

**Expected:** we see a password comparision for some strings concatenated together.

### exploitation: Password Solution (command 2)

Let's start by looking at the Python source code (with some empty lines removed) In the level_1_pw_check function we see a password comparision for some strings concatenated together. The plus operator just adds the strings together resulting in the string ak98-=90adfjhgj321sleuth9000. Use this as the password when running the script and you get the flag

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/Patchme.py]
└─$ python patchme.flag.py
Please enter correct password for flag: ak98-=90adfjhgj321sleuth9000
Welcome back... your flag, user:
<REDACTED_FLAG>
```

**Expected:** we see a password comparision for some strings concatenated together.

### exploitation: Patching Solution

A likely more intended solution based on the challenge name is to modify the source and remove the password check. Then we run the modified script to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/Patchme.py]
└─$ cp patchme.flag.py patchme.patched.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/Patchme.py]
└─$ vi patchme.patched.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/Patchme.py]
└─$ cat patchme.patched.py
### THIS FUNCTION WILL NOT HELP YOU FIND THE FLAG --LT ########################
def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])
###############################################################################

flag_enc = open('flag.txt.enc', 'rb').read()

print("Welcome back... your flag, user:")
decryption = str_xor(flag_enc.decode(), "utilitarian")
print(decryption)
```

### exploitation: Patching Solution (command 2)

A likely more intended solution based on the challenge name is to modify the source and remove the password check. Then we run the modified script to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/Patchme.py]
└─$ python patchme.patched.py
Welcome back... your flag, user:
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/patchme.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/patchme.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
