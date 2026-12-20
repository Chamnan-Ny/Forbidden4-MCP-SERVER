# HEEEEEEERE'S Johnny!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAF6D0B3A4A78338`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/HEEEEEEERE'S Johnny!.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/HEEEEEEERE'S%20Johnny!.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** picoCTF
**Difficulty:** 

## Description

Okay, so we found some important looking files on a linux computer. Maybe they can be used to get a password to the process. Connect with nc 2018shell3.picoctf.com 38860. Files can be found here: _passwd_ _shadow_.

## Concept

Okay, so we found some important looking files on a linux computer. Maybe they can be used to get a password to the process. Connect with nc 2018shell3.picoctf.com 38860. Files can be found here: _passwd_ _shadow_.

## Objective

Reproduce the documented solution for HEEEEEEERE'S Johnny! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

netcat, file, john

## Phases

### exploitation: Solution:

We can use John the Ripper to crack the password. First we use the unshadow utility to combine the passwd and shadow files and output them in the format of the traditional Unix password file: Then we run john to try and crack the password: The password is password1. Now we can connect to the remote host and obtain the flag: The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# nc 2018shell3.picoctf.com 38860
Username: root
Password: <REDACTED_SECRET>
<REDACTED_FLAG>
```

**Expected:** root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# cat passwd 
root:x:0:0:root:/root:/bin/bash
root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# cat shadow 
root:$6$IGI9prWh$ZHToiAnzeD1Swp.zQzJ/Gv.iViy39EmjVsg3nsZlfejvrAjhmp5jY.1N6aRbjFJVQX8hHmTh7Oly3NzogaH8c1:17770:0:99999:7:::
...
root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# unshadow passwd shadow > input.txt
root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# cat input.txt 
root:$6$IGI9prWh$ZHToiAnzeD1Swp.zQzJ/Gv.iViy39EmjVsg3nsZlfejvrAjhmp5jY.1N6aRbjFJVQX8hHmTh7Oly3NzogaH8c1:0:0:root:/root:/bin/bash
...
root@kali:/media/sf_CTFs/pico/HEEEEEEERES_Johnny# john input.txt 
Warning: detected hash type "sha512crypt", but the string is also recognized as "crypt"
Use the "--format=crypt" option to force loading these as that type instead
Using default input encoding: UTF-8
Loaded 1 password hash (sha512crypt, crypt(3) $6$ [SHA512 128/128 AVX 2x])
Press 'q' or Ctrl-C to abort, almost any other key for status
password1        (root)
1g 0:00:00:01 DONE 2/3 (2018-10-08 23:22) 0.6666g/s 587.4p/s 587.4c/s 587.4C/s 123456..green
Use the "--show" option to display all of the cracked passwords reliably
Session completed
root@kali:/media/sf_CTF

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/HEEEEEEERE'S Johnny!.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/HEEEEEEERE'S%20Johnny!.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
