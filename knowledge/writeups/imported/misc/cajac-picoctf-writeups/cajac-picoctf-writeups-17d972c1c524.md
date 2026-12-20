# PW Crack 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EF00DD767A24DA2`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/PW_Crack_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/245

## Concept

Challenge link: https://learn.cylabacademy.org/library/245

## Objective

Reproduce the documented solution for PW Crack 1 and recover the flag.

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

Challenge link: https://learn.cylabacademy.org/library/245

**Expected:** Level: Easy
Points: 25
Tags: Beginner picoMini 2022, General Skills, password_cracking
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you crack the password to get the flag?

Download the password checker here and you'll need the encrypted flag in the same directory too.

Hints:
1. To view the file in the webshell, do: $ nano level1.py
2. To exit nano, press Ctrl and x and follow the on-screen prompts.
3. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The most interesting part is of course the IF statement where we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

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

flag_enc = open('level1.flag.txt.enc', 'rb').read()

def level_1_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    if( user_pw == "691d"):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")

level_1_pw_check()
```

**Expected:** we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

### exploitation: Solution (command 2)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The most interesting part is of course the IF statement where we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

```python
user_pw = input("Please enter correct password for flag: ")
    if( user_pw == "691d"):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
```

**Expected:** we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

### exploitation: Solution (command 3)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The most interesting part is of course the IF statement where we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/PW_Crack_1]
└─$ python level1.py
Please enter correct password for flag: 691d
Welcome back... your flag, user:
<REDACTED_FLAG>
```

**Expected:** we see the password in plain text With knowledge of the password (691d) we can run the script to get the flag For additional information, please see the references below.

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/246

**Expected:** Level: Easy
Points: 35
Tags: Beginner picoMini 2022, General Skills, password_cracking
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you crack the password to get the flag?

Download the password checker here and you'll need the encrypted flag in the same directory too.

Hints:
1. Does that encoding look familiar?
2. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) As in the previous challenge, the interesting part is the IF statement The password is encoded as ASCII-numbers. To get the password in plain text you can either Lookup the characters manually in an ASCII-table Use an interactive Python session to give you the answer (see below) Using Python to get the password So the password is 4ec9. Finally, we run the script to get the flag For additional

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

flag_enc = open('level2.flag.txt.enc', 'rb').read()

def level_2_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    if( user_pw == chr(0x34) + chr(0x65) + chr(0x63) + chr(0x39) ):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")

level_2_pw_check()
```

### exploitation: Solution (command 2)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) As in the previous challenge, the interesting part is the IF statement The password is encoded as ASCII-numbers. To get the password in plain text you can either Lookup the characters manually in an ASCII-table Use an interactive Python session to give you the answer (see below) Using Python to get the password So the password is 4ec9. Finally, we run the script to get the flag For additional

```python
user_pw = input("Please enter correct password for flag: ")
    if( user_pw == chr(0x34) + chr(0x65) + chr(0x63) + chr(0x39) ):
        print("Welcome back... your flag, user:")
```

### exploitation: Solution (command 3)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) As in the previous challenge, the interesting part is the IF statement The password is encoded as ASCII-numbers. To get the password in plain text you can either Lookup the characters manually in an ASCII-table Use an interactive Python session to give you the answer (see below) Using Python to get the password So the password is 4ec9. Finally, we run the script to get the flag For additional

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/PW_Crack_2]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print(chr(0x34) + chr(0x65) + chr(0x63) + chr(0x39))
4ec9
>>> quit()
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/PW_Crack_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_1.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
