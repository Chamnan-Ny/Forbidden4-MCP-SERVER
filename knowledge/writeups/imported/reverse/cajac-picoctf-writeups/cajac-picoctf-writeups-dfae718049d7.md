# keygenme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB6A6140603C2E78`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/keygenme-py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/keygenme-py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/121

## Concept

Challenge link: https://learn.cylabacademy.org/library/121

## Objective

Reproduce the documented solution for keygenme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyze the Python script
- Analyze the Python script (command 2)
- Analyze the Python script (command 3)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/121

**Expected:** Level: Medium
Points: 30
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:

keygenme-trial.py

Hints:
(None)

### analysis: Analyze the Python script

Let's start by looking at the beginning of the script There we have what seems to be most parts of the flag, apart from a unknown dynamic part. Further down we have a menu function called menu_trial Let's check the enter_license function next It calls the check_key function so let's investigate that Ah, here we have the dynamic part. It checks a number of hash digits, in some strange order, of the trial user name.

```python
#============================================================================#
#============================ARCANE CALCULATOR===============================#
#============================================================================#

import hashlib
from cryptography.fernet import Fernet
import base64

# GLOBALS --v
arcane_loop_trial = True
jump_into_full = False
full_version_code = ""

username_trial = "GOUGH"
bUsername_trial = b"GOUGH"

key_part_static1_trial = "<REDACTED_FLAG>
```

### analysis: Analyze the Python script (command 2)

Let's start by looking at the beginning of the script There we have what seems to be most parts of the flag, apart from a unknown dynamic part. Further down we have a menu function called menu_trial Let's check the enter_license function next It calls the check_key function so let's investigate that Ah, here we have the dynamic part. It checks a number of hash digits, in some strange order, of the trial user name.

```python
def menu_trial():
    print("___Arcane Calculator___\n\n\
Menu:\n\
(a) Estimate Astral Projection Mana Burn\n\
(b) [LOCKED] Estimate Astral Slingshot Approach Vector\n\
(c) Enter License Key\n\
(d) Exit Arcane Calculator")

    choice = input("What would you like to do, "+ username_trial +" (a/b/c/d)? ")
    
    if not validate_choice(choice):
        print("\n\nInvalid choice!\n\n")
        return
    
    if choice == "a":
        estimate_burn()
    elif choice == "b":
        locked_estimate_vector()
    elif choice == "c":
        enter_license()
    elif choice == "d":
        global arcane_loop_trial
        arcane_loop_trial = False
        print("Bye!")
    else:
        print("That choice is not valid. Please enter a single, valid \
lowercase letter choice (a/b/c/d).")
```

### analysis: Analyze the Python script (command 3)

Let's start by looking at the beginning of the script There we have what seems to be most parts of the flag, apart from a unknown dynamic part. Further down we have a menu function called menu_trial Let's check the enter_license function next It calls the check_key function so let's investigate that Ah, here we have the dynamic part. It checks a number of hash digits, in some strange order, of the trial user name.

```python
def enter_license():
    user_key = input("\nEnter your license key: ")
    user_key = user_key.strip()

    global bUsername_trial
    
    if check_key(user_key, bUsername_trial):
        decrypt_full_version(user_key)
    else:
        print("\nKey is NOT VALID. Check your data entry.\n\n")
```

### flag_recovery: Get the flag

Let's make a small script to compile the complete flag Then, make sure the script is executable and run it to get the flag

```python
#!/usr/bin/python

import hashlib

# Static parts
key_part_static1_trial = "<REDACTED_FLAG>"

# Dynamic part - same as in the check_key function
bUsername_trial = b"GOUGH"
hash = hashlib.sha256(bUsername_trial).hexdigest()
dynamic = hash[4] + hash[5] + hash[3] + hash[6] + hash[2] + hash[7] + hash[1] + hash[8]

flag = "<REDACTED_FLAG>"
print(flag)
```

### flag_recovery: Get the flag (command 2)

Let's make a small script to compile the complete flag Then, make sure the script is executable and run it to get the flag

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/keygenme-py]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/keygenme-py]
└─$ ./solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/keygenme-py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/keygenme-py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
