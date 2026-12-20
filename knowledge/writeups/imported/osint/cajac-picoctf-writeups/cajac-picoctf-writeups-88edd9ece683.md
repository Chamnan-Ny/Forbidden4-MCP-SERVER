# Password Profiler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07DC1C6667DB996A`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/Password_Profiler.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Password_Profiler.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/712

## Concept

Challenge link: https://learn.cylabacademy.org/library/712

## Objective

Reproduce the documented solution for Password Profiler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Create a custom wordlist
- Get the flag

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/712

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
We intercepted a suspicious file from a system, but instead of the password itself, it only contains its SHA-1 hash. 
Using OSINT techniques, you are provided with personal details about the target. Your task is to leverage this 
information to generate a custom password list and recover the original password by matching its hash. 
Download the following files:

userinfo: Contains the personal details.
hash: Contains the SHA-1 hash of the password.
check_password: Script to test passwords against the hash.

Hints:
1. CUPP is a Python tool for generating custom wordlists from personal data.

### exploitation: Solution

We start by checking out the given files:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ ls
check_password.py  hash.txt  userinfo.txt

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ cat check_password.py
#!/usr/bin/env python3
import hashlib

HASH_FILE = "hash.txt"
WORDLIST_FILE = "passwords.txt" # wordlist that was generated using CUPP

def load_hash():
    with open(HASH_FILE, "r") as f:
        return f.read().strip()

def crack_password(target_hash):
    with open(WORDLIST_FILE, "r", encoding="utf-8", errors="ignore") as f:
        for password in f:
            password = <REDACTED_SECRET>
            if hashlib.sha1(password.encode()).hexdigest() == target_hash:
                return password
    return None

if __name__ == "__main__":
    target_hash = load_hash()
    result = crack_password(target_hash)
    if result:
        print(f"Password found: <REDACTED_FLAG>}}")
    else:
        print("No match found.")

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ cat hash.txt
3d92bc3071ba0fb04cf57eaabc3d23135dbce2d0

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ cat userinfo.txt
First Name: Alice
Surname: Johnson
Nickname: AJ
Birthdate: 15-07-1990
Partner's Name: Bob
Child's Name: Charlie
```

### analysis: Create a custom wordlist

Next, we create a custom wordlist with cupp. The wordlist should be called passwords.txt. Install cupp with sudo apt install cupp if needed.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ cupp
/usr/bin/cupp:146: SyntaxWarning: "\ " is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\ "? A raw string is also an option.
  print("      \                     # User")
/usr/bin/cupp:147: SyntaxWarning: "\ " is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\ "? A raw string is also an option.
  print("       \   \033[1;31m,__,\033[1;m             # Passwords")
/usr/bin/cupp:148: SyntaxWarning: "\ " is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\ "? A raw string is also an option.
  print("        \  \033[1;31m(\033[1;moo\033[1;31m)____\033[1;m         # Profiler")
/usr/bin/cupp:149: SyntaxWarning: "\ " is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\ "? A raw string is also an option.
  print("           \033[1;31m(__)    )\ \033[1;

### flag_recovery: Get the flag

Finally, we run the password checking script to get the flag: For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ chmod +x check_password.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Password_Profiler]
└─$ ./check_password.py
Password found: academy{}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/Password_Profiler.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Password_Profiler.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
