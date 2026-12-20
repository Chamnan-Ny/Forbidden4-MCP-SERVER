# packer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24DE8849DE888A8D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Reverse_Engineering/packer.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/packer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/421

## Concept

We start with some basic analysis of the file Ah, UPX (Ultimate Packer for eXecutables) have been used and we are looking for a password.

## Objective

Reproduce the documented solution for packer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Unpack the file
- Get the flag

## Tools

python, strings, file, john

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/421

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2024, Reverse Engineering, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL
 
Description:
Reverse this linux executable?
binary
 
Hints:
1. What can we do to reduce the size of a binary after compiling it.

### analysis: Basic file analysis

We start with some basic analysis of the file Ah, UPX (Ultimate Packer for eXecutables) have been used and we are looking for a password.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/packer]
└─$ file out
out: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/packer]
└─$ strings -n 8 out
AWAVAUATUS
7069636fH

Enter the password
o unlock,is file:
lagX7069636f4354467b5539585f

HLP''''TX\c''''jr|
PROT_EXEC|PROT_WRITE failed.
$Info: This file is packed with the UPX executable packer http://upx.sf.net $
$Id: UPX 3.95 Copyright (C) 1996-2018 the UPX Team. All Rights Reserved. $
/proc/self/exe

l(0BhKCo
p$mkqui#
Z/-id%ABI-
```

### analysis: Unpack the file

UPX-packed files can be unpacked/decompressed with upx -d Now we can check for strings again We have a possible password (xeon_phi) and what is likely a hex-encoded flag. It starts with 7069636f which is ASCII for pico.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/packer]
└─$ upx -d -o unpacked out   
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2024
UPX 4.2.2       Markus Oberhumer, Laszlo Molnar & John Reiser    Jan 3rd 2024

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
[WARNING] bad b_info at 0x4b718

[WARNING] ... recovery at 0x4b714

    877724 
AWAVAUATUSH
[]A\A]A^A_
Enter

### flag_recovery: Get the flag

The password turned out to be incorrect but we can get the flag with one-liners in python or xxd. The python way or the xxd way For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/packer]
└─$ python -c "print(bytes.fromhex('7069636f4354467b5539585f556e5034636b314e365f42316e34526933535f65313930633366337d'))"
b'<REDACTED_FLAG>'
```

### flag_recovery: Get the flag (command 2)

The password turned out to be incorrect but we can get the flag with one-liners in python or xxd. The python way or the xxd way For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/packer]
└─$ echo '7069636f4354467b5539585f556e5034636b314e365f42316e34526933535f65313930633366337d' | xxd -r -p
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Reverse_Engineering/packer.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/packer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
