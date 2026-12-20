# credstuff

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69AE1F1C463EDC95`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/credstuff.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/credstuff.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/261

## Concept

Challenge link: https://learn.cylabacademy.org/library/261

## Objective

Reproduce the documented solution for credstuff and recover the flag.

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

Challenge link: https://learn.cylabacademy.org/library/261

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG / LT 'SYREAL' JONES

Description:
We found a leak of a blackmarket website's login credentials. 

Can you find the password of the user cultiris and successfully decrypt it?
Download the leak here.

The first user in usernames.txt corresponds to the first password in passwords.txt. 
The second user corresponds to the second password, and so on.

Hints:
1. Maybe other passwords will have hints about the leak?

### exploitation: Solution

Let's start by unpacking the tar-file and looking at the containing files Now we check what line number the user is located at with grep -n Then we use cat -n in a similar fashion the get the corresponding password Hhm, the password looks like it's ROT-13 encoded (or any other number of rotations). Let's not bother about the exact number of rotations and brute force it in Python which a script called bf.py Finally, run the script to get the flag This time it was standard ROT-13. For additional i

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Credstuff]
└─$ tar xvf leak.tar
leak/
leak/passwords.txt
leak/usernames.txt

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Credstuff]
└─$ cd leak

┌──(kali㉿kali)-[/picoCTF_2022/Cryptography/Credstuff/leak]
└─$ head passwords.txt
CMPTmLrgfYCexGzJu6TbdGwZa
GK73YKE2XD2TEnvJeHRBdfpt2
UukmEk5NCPGUSfs5tGWPK26gG
kaL36YJtvZMdbTdLuQRx84t85
K9gzHFpwF2azPayAUSrcL8fJ9
rYrtRbkHvJzPmDwzD6gSDbAE3
kfcVXjcFkvNQQPpATErx6eVDd
kDrPVvMakUsNd7BvmJtK3ACY4
dvDvWjzXNk8WwqEzJ5P2FP5YH
86L5w4sH9ZXTCPAa5ExMSPFNh

┌──(kali㉿kali)-[/picoCTF_2022/Cryptography/Credstuff/leak]
└─$ head usernames.txt
engineerrissoles
icebunt
fruitfultry
celebritypentathlon
galoshesopinion
favorboeing
bindingcouch
entersalad
ruthlessconfidence
coupleelevator
```

### exploitation: Solution (command 2)

Let's start by unpacking the tar-file and looking at the containing files Now we check what line number the user is located at with grep -n Then we use cat -n in a similar fashion the get the corresponding password Hhm, the password looks like it's ROT-13 encoded (or any other number of rotations). Let's not bother about the exact number of rotations and brute force it in Python which a script called bf.py Finally, run the script to get the flag This time it was standard ROT-13. For additional i

```bash
┌──(kali㉿kali)-[/picoCTF_2022/Cryptography/Credstuff/leak]
└─$ grep -n cultiris usernames.txt
378:cultiris
```

### exploitation: Solution (command 3)

Let's start by unpacking the tar-file and looking at the containing files Now we check what line number the user is located at with grep -n Then we use cat -n in a similar fashion the get the corresponding password Hhm, the password looks like it's ROT-13 encoded (or any other number of rotations). Let's not bother about the exact number of rotations and brute force it in Python which a script called bf.py Finally, run the script to get the flag This time it was standard ROT-13. For additional i

```bash
┌──(kali㉿kali)-[/picoCTF_2022/Cryptography/Credstuff/leak]
└─$ cat -n passwords.txt| grep 378
   378  <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/credstuff.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/credstuff.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
