# Disk, disk, sleuth!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-594F9750EE7C68A6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/Disk_disk_sleuth.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Disk_disk_sleuth.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/113

## Concept

Challenge link: https://learn.cylabacademy.org/library/113

## Objective

Reproduce the documented solution for Disk, disk, sleuth! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

strings, file, sleuthkit

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/113

**Expected:** Level: Medium
Points: 110
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
Use `srch_strings` from the sleuthkit and some terminal-fu to find a flag in this disk image: 
dds1-alpine.flag.img.gz

Hints:
1. Have you ever used `file` to determine what a file was?
2. Relevant terminal-fu in picoGym: https://play.picoctf.org/practice/challenge/85
3. Mastering this terminal-fu would enable you to find the flag in a single command: 
   https://play.picoctf.org/practice/challenge/48
4. Using your own computer, you could use qemu to boot from this disk!

### exploitation: Solution

Let's start with unpacking the given file So we have a disk image with a MBR boot sector and one partition. Let's search for strings in the image with either srch_strings or strings Both seem to work equally well and find the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Disk_disk_sleuth]
└─$ gunzip dds1-alpine.flag.img.gz
gzip: dds1-alpine.flag.img: Value too large for defined data type

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Disk_disk_sleuth]
└─$ file dds1-alpine.flag.img
dds1-alpine.flag.img: DOS/MBR boot sector; partition 1 : ID=0x83, active, start-CHS (0x0,32,33), end-CHS (0x10,81,1), startsector 2048, 260096 sectors
```

### exploitation: Solution (command 2)

Let's start with unpacking the given file So we have a disk image with a MBR boot sector and one partition. Let's search for strings in the image with either srch_strings or strings Both seem to work equally well and find the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Disk_disk_sleuth]
└─$ strings -n 8 dds1-alpine.flag.img | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Disk_disk_sleuth]
└─$ srch_strings dds1-alpine.flag.img | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/Disk_disk_sleuth.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Disk_disk_sleuth.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
