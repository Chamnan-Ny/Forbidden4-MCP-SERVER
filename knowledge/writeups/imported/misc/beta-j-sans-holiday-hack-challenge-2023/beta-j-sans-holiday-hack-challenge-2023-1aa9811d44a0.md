# OBJECTIVE 7 - Linux PrivEsc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACD8D8CAA55BA3F0`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 07 - Linux PrivEsc .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2007%20-%20Linux%20PrivEsc%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 13.26% of challenge participants_

## Concept

_Completed by 13.26% of challenge participants_

## Objective

_Completed by 13.26% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

file

## Phases

### analysis: PROCEDURE :

Let’s start this challenge by looking in the /bin folder to see what tools we have to our disposition: ~$ cd /bin /bin$ ls -la | grep rwsr This gives us a list of applications we can run with root privileges. Simplecopy is particularly interesting as it will allow us to copy (and overwrite) and file to any directory with root privileges. So, we should be able to create a new user by overriding the existing /etc/passwd file with a manually crafted one. First, we copy the contents of /etc/passwd t

Documented artifact:
-rwsr-xr-x 1 root root     85064 Nov 29  2022 chfn
-rwsr-xr-x 1 root root     53040 Nov 29  2022 chsh
-rwsr-xr-x 1 root root     88464 Nov 29  2022 gpasswd
-rwsr-xr-x 1 root root     55528 May 30  2023 mount
-rwsr-xr-x 1 root root     44784 Nov 29  2022 newgrp
-rwsr-xr-x 1 root root     68208 Nov 29  2022 passwd
-rwsr-xr-x 1 root root     16952 Dec  2 22:17 simplecopy
-rwsr-xr-x 1 root root     67816 May 30  2023 su
-rwsr-xr-x 1 root root     39144 May 30  2023 umount

**Expected:** abCF8jIEHXtsw
...
Password: 
<REDACTED_SECRET>
...
Root

### analysis: PROCEDURE : (command 2)

Let’s start this challenge by looking in the /bin folder to see what tools we have to our disposition: ~$ cd /bin /bin$ ls -la | grep rwsr This gives us a list of applications we can run with root privileges. Simplecopy is particularly interesting as it will allow us to copy (and overwrite) and file to any directory with root privileges. So, we should be able to create a new user by overriding the existing /etc/passwd file with a manually crafted one. First, we copy the contents of /etc/passwd t

```bash
/home/elf# cd /root
~# ./runmetoanswer
```

**Expected:** abCF8jIEHXtsw
...
Password: 
<REDACTED_SECRET>
...
Root

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 07 - Linux PrivEsc .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2007%20-%20Linux%20PrivEsc%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
