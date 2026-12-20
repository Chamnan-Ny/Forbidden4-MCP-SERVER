# REbase

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD2B6DE9A0FA25C3`
> Repository: Dvd848/CTFs
> Original path: 2019_MITRE_CTF/REbase.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/REbase.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2019 MITRE CTF
**Difficulty:** 

## Description

You receive an ELF binary which you must unlock with a key. Find the key and it will contain your flag.

## Concept

You receive an ELF binary which you must unlock with a key. Find the key and it will contain your flag.

## Objective

Reproduce the documented solution for REbase and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, strings, file, john

## Phases

### exploitation: Solution:

Let's start by inspecting the binary: It looks like the program is outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful. However the resemblance to Base64 behavior is very high: It looks like the padding character is identical to Base64 ("="), and that each encoded character represents 6 bits of data. Therefore, three 8-bit bytes are represented by four 6-bit encoded characters - just like Base64. Another observation is that if we try to enter "MCA{

```bash
root@kali:/media/sf_CTFs/mitre/rebase# file REbase-fix
REbase-fix: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, stripped
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix
Usage: ./REbase flag
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix test
4
rUC/C/==
ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8=
Try Again :(
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix my_flag
7
wBsyMdbibi==
ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8=
Try Again :(
```

**Expected:** outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful.

### exploitation: Solution: (command 2)

Let's start by inspecting the binary: It looks like the program is outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful. However the resemblance to Base64 behavior is very high: It looks like the padding character is identical to Base64 ("="), and that each encoded character represents 6 bits of data. Therefore, three 8-bit bytes are represented by four 6-bit encoded characters - just like Base64. Another observation is that if we try to enter "MCA{

```bash
root@kali:/media/sf_CTFs/mitre/rebase# echo rUC/C/== | base64 -d && echo
@

root@kali:/media/sf_CTFs/mitre/rebase# echo wBsyMdbibi== | base64 -d && echo
1n
root@kali:/media/sf_CTFs/mitre/rebase# echo ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8= | base64 -d && echo
N2_fy"s
```

**Expected:** outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful.

### exploitation: Solution: (command 3)

Let's start by inspecting the binary: It looks like the program is outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful. However the resemblance to Base64 behavior is very high: It looks like the padding character is identical to Base64 ("="), and that each encoded character represents 6 bits of data. Therefore, three 8-bit bytes are represented by four 6-bit encoded characters - just like Base64. Another observation is that if we try to enter "MCA{

```bash
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix a
1
QQ==
ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8=
Try Again :(
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix aa
2
QWi=
ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8=
Try Again :(
root@kali:/media/sf_CTFs/mitre/rebase# ./REbase-fix aaa
3
NVYi
ZXFWtmKgDZCyrmC5B+CiVfsyXUCQVfsyZRFzDU4yX2YCD/F5Ih8=
Try Again :(
(root@kali:/media/sf_CTFs/mitre/rebase# echo -n 'a' | base64
YQ==
root@kali:/media/sf_CTFs/mitre/rebase# echo -n 'aa' | base64
YWE=
root@kali:/media/sf_CTFs/mitre/rebase# echo -n 'aaa' | base64
YWFh)
```

**Expected:** outputting base64-encoded messages, let's try to decode them: This does not appear to be meaningful.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_MITRE_CTF/REbase.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/REbase.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
