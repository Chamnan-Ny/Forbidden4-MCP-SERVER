# SUDO MAKE ME A SANDWICH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-321DE2857210A699`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/sudo_make_me_a_sandwich.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/sudo_make_me_a_sandwich.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you read the flag? The challenge provides SSH access to a system where the flag exists but normal permissions prevent reading it.

## Concept

After connecting via SSH: The home directory contains a flag file: However, attempting to read it fails: Output: Checking file permissions: Result: The file belongs to root, so the current user cannot read it.

## Objective

To see if any commands can be run with elevated privileges: Output: This means the user can run emacs as root without a password.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)
- Checking Sudo Permissions

## Tools

file

## Phases

### analysis: Initial Analysis

After connecting via SSH: The home directory contains a flag file: However, attempting to read it fails: Output: Checking file permissions: Result: The file belongs to root, so the current user cannot read it.

```bash
ssh -p 61214 ctf-player@green-hill.picoctf.net
```

**Expected:** Permission denied
...
-r--r----- 1 root root flag.txt

### analysis: Initial Analysis (command 2)

After connecting via SSH: The home directory contains a flag file: However, attempting to read it fails: Output: Checking file permissions: Result: The file belongs to root, so the current user cannot read it.

```bash
ls
flag.txt
```

**Expected:** Permission denied
...
-r--r----- 1 root root flag.txt

### analysis: Initial Analysis (command 3)

After connecting via SSH: The home directory contains a flag file: However, attempting to read it fails: Output: Checking file permissions: Result: The file belongs to root, so the current user cannot read it.

```bash
cat flag.txt
```

**Expected:** Permission denied
...
-r--r----- 1 root root flag.txt

### privilege_escalation: Checking Sudo Permissions

To see if any commands can be run with elevated privileges: Output: This means the user can run emacs as root without a password.

**Expected:** sudo -l
...
(ALL) NOPASSWD: /bin/emacs

### exploitation: Exploit

Launch emacs with sudo: Inside emacs, open the flag file: Since emacs is running as root, it can read the protected file.

**Expected:** sudo emacs
...
Ctrl + x
Ctrl + f
flag.txt

## Lessons Learned

- Allowing editors in sudo rules is dangerous
- Editors like emacs allow opening arbitrary files
- Misconfigured sudo permissions often lead to privilege escalation

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/sudo_make_me_a_sandwich.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/sudo_make_me_a_sandwich.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
