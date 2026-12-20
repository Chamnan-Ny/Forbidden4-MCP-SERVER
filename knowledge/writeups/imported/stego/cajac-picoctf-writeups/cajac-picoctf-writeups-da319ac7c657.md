# Tab, Tab, Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF0641D9128E202A`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/General_Skills/Tab_Tab_Attack.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Tab_Tab_Attack.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/176

## Concept

Challenge link: https://learn.cylabacademy.org/library/176

## Objective

Reproduce the documented solution for Tab, Tab, Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Tab Solution
- Tab Solution (command 2)
- Tab Solution (command 3)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/176

**Expected:** Level: Easy
Points: 20
Tags: picoCTF 2021, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
Using tabcomplete in the Terminal will add years to your life, esp. when dealing with 
long rambling directory structures and filenames: Addadshashanammu.zip
 
Hints:
1. After `unzip`ing, this problem can be solved with 11 button-presses...(mostly Tab)...

### exploitation: Tab Solution

Based on the challenge name this is the likely intended solution. The challenge is mainly an exercise in how to use tab completion. First we need to unpack the file with unzip Then we need to change directory with cd to the find the file. Use TAB twice to automatically complete the directory names. Let's check what kind of file it is with file Ah, a 64-bit ELF binary. Why not run it? And there is the flag!

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Tab_Tab_Attack]
└─$ unzip Addadshashanammu.zip
Archive:  Addadshashanammu.zip
   creating: Addadshashanammu/
   creating: Addadshashanammu/Almurbalarammi/
   creating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/
   creating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/
   creating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/
   creating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/Onnissiralis/
   creating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku/
  inflating: Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku/fang-of-haynekhtnamet
```

### exploitation: Tab Solution (command 2)

Based on the challenge name this is the likely intended solution. The challenge is mainly an exercise in how to use tab completion. First we need to unpack the file with unzip Then we need to change directory with cd to the find the file. Use TAB twice to automatically complete the directory names. Let's check what kind of file it is with file Ah, a 64-bit ELF binary. Why not run it? And there is the flag!

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Tab_Tab_Attack]
└─$ cd Addadshashanammu/Almurbalarammi/Ashalmimilkala/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku

┌──(kali㉿kali)-[/mnt/…/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku]
└─$ ls
fang-of-haynekhtnamet
```

### exploitation: Tab Solution (command 3)

Based on the challenge name this is the likely intended solution. The challenge is mainly an exercise in how to use tab completion. First we need to unpack the file with unzip Then we need to change directory with cd to the find the file. Use TAB twice to automatically complete the directory names. Let's check what kind of file it is with file Ah, a 64-bit ELF binary. Why not run it? And there is the flag!

```bash
┌──(kali㉿kali)-[/mnt/…/Assurnabitashpi/Maelkashishi/Onnissiralis/Ularradallaku]
└─$ file fang-of-haynekhtnamet
fang-of-haynekhtnamet: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=fcea24fb5379795a123bb860267d815e889a6d23, not stripped
```

### exploitation: Smart Unpack Solution

A smarter solution is to unpack the zip-file without recreating the directory structure (-j parameter) Then we run the program to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Tab_Tab_Attack]
└─$ unzip -j Addadshashanammu.zip
Archive:  Addadshashanammu.zip
  inflating: fang-of-haynekhtnamet

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Tab_Tab_Attack]
└─$ file fang-of-haynekhtnamet
fang-of-haynekhtnamet: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=fcea24fb5379795a123bb860267d815e889a6d23, not stripped
```

### exploitation: Smart Unpack Solution (command 2)

A smarter solution is to unpack the zip-file without recreating the directory structure (-j parameter) Then we run the program to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Tab_Tab_Attack]
└─$ ./fang-of-haynekhtnamet
*ZAP!* <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/General_Skills/Tab_Tab_Attack.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Tab_Tab_Attack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
