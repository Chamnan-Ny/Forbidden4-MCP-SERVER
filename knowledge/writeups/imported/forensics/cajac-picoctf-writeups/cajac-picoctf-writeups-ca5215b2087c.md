# like1000

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D93809FC51ACE9AD`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/like1000.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/like1000.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/81

## Concept

Challenge link: https://learn.cylabacademy.org/library/81

## Objective

Reproduce the documented solution for like1000 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/81

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY
 
Description:
This .tar file got tarred a lot.

Hints:
1. Try and script this, it'll save you a lot of time

### exploitation: Solution

Let's start by untaring the file. Hhm, there will probably be 1000 files but let's verify the next step as well. Yes, let's script this as suggested in the hint. Then we make sure the script is executable and run it The unpacking will take a few minutes. To view the flag use a tool such as eog of feh. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Like1000]
└─$ tar xfv 1000.tar
999.tar
filler.txt
```

### exploitation: Solution (command 2)

Let's start by untaring the file. Hhm, there will probably be 1000 files but let's verify the next step as well. Yes, let's script this as suggested in the hint. Then we make sure the script is executable and run it The unpacking will take a few minutes. To view the flag use a tool such as eog of feh. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Like1000]
└─$ tar xfv 999.tar
998.tar
filler.txt
```

### exploitation: Solution (command 3)

Let's start by untaring the file. Hhm, there will probably be 1000 files but let's verify the next step as well. Yes, let's script this as suggested in the hint. Then we make sure the script is executable and run it The unpacking will take a few minutes. To view the flag use a tool such as eog of feh. For additional information, please see the references below.

```bash
#!/bin/bash

for i in $(seq 1000 -1 1)
do
  tar xvf $i.tar
  rm filler.txt
  rm $i.tar
done
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/like1000.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/like1000.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
