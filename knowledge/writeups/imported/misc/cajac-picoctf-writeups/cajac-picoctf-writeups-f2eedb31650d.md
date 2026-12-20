# MultiCode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB53B5E27B079056`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/MultiCode.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/MultiCode.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/710

## Concept

Challenge link: https://learn.cylabacademy.org/library/710

## Objective

Reproduce the documented solution for MultiCode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/710

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
We intercepted a suspiciously encoded message, but it’s clearly hiding a flag. No encryption, just multiple 
layers of obfuscation. Can you peel back the layers and reveal the truth? Download the message.

Hints:
1. The flag has been wrapped in several layers of common encodings such as ROT13, URL encoding, Hex, 
   and Base64. Can you figure out the order to peel them back?
2. A tool like CyberChef can be interesting.

### exploitation: Solution

We start by checking out the encoded message: The first layer seems to be Base64-encoding. And this layer looks like hexadecimal. The %7B and %7D looks like URL-encoding. We can decode them with url from Binary Refinery.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt
NmU3MDZlNzE3MjdhNmMyNTM3NDI2MTcyNjY2NzcyNzE1ZjcyNjE3MDMwNzE3NjYxNzQ1ZjM2NzIzNDM5NmUzODM3MzkyNTM3NDQ=
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d
6e706e71727a6c2537426172666772715f72617030717661745f367234396e383739253744

### exploitation: Solution (command 2)

We start by checking out the encoded message: The first layer seems to be Base64-encoding. And this layer looks like hexadecimal. The %7B and %7D looks like URL-encoding. We can decode them with url from Binary Refinery.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d | xxd -r -p
npnqrzl%7Barfgrq_rap0qvat_6r49n879%7D
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d
6e706e71727a6c2537426172666772715f72617030717661745f367234396e383739253744

### exploitation: Solution (command 3)

We start by checking out the encoded message: The first layer seems to be Base64-encoding. And this layer looks like hexadecimal. The %7B and %7D looks like URL-encoding. We can decode them with url from Binary Refinery.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ source ~/Python_venvs/Binary_Refinery/bin/activate

┌──(Binary_Refinery)─(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d | xxd -r -p | url
<REDACTED_FLAG>
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d
6e706e71727a6c2537426172666772715f72617030717661745f367234396e383739253744

### flag_recovery: Get the flag via command line

The final layer is ROT13-encoding which we can decode with rot13 from bsdgames. Install it with sudo apt install bsdgames if needed.

```bash
┌──(Binary_Refinery)─(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/MultiCode]
└─$ cat message.txt | base64 -d | xxd -r -p | url | rot13
academy{}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/MultiCode.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/MultiCode.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
