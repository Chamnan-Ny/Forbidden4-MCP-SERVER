# DISKO 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B05F7563575BF3C`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Forensics/DISKO_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/505

## Concept

We start by unpacking the disk image and check the disk type We have a disk with a MBR boot sector and a FAT32 file system.

## Objective

Reproduce the documented solution for DISKO 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic disk analysis
- Get the flag

## Tools

strings, file, sleuthkit

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/505

**Expected:** Level: Easy
Points: 1
Tags: Challenge Library Exclusive, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Darkraicg492

Description:
Can you find the flag in this disk image?

Download the disk image here.

Hints:
1. Maybe Strings could help? If only there was a way to do that?

### analysis: Unpacking and basic disk analysis

We start by unpacking the disk image and check the disk type We have a disk with a MBR boot sector and a FAT32 file system.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_1]
└─$ ls -l              
total 20005
-rwxrwxrwx 1 root root 20484476 Jun 29 18:30 disko-1.dd.gz

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_1]
└─$ gzip -d disko-1.dd.gz 
gzip: disko-1.dd: Value too large for defined data type

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_1]
└─$ ls -la
total 51200
drwxrwxrwx 1 root root        0 Jun 29 18:35 .
drwxrwxrwx 1 root root        0 Jun 29 18:26 ..
-rwxrwxrwx 1 root root 52428800 Jun 29 18:30 disko-1.dd

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_1]
└─$ file disko-1.dd            
disko-1.dd: DOS/MBR boot sector, code offset 0x58+2, OEM-ID "mkfs.fat", Media descriptor 0xf8, sectors/track 32, heads 8, sectors 102400 (volumes > 32 MB), FAT (32 bit), sectors/FAT 788, serial number 0x241a4420, unlabeled

### flag_recovery: Get the flag

To get the flag, we can extract all the strings and grep for the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_1]
└─$ strings -n 8 disko-1.dd | grep picoCTF
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Forensics/DISKO_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
