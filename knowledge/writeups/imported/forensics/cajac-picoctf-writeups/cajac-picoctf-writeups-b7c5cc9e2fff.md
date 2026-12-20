# DISKO 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB974AE1FBDE950F`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Forensics/DISKO_2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/506

## Concept

We start by unpacking the disk image and check the disk type Next, we want to examine the partition table. This can be done with either mmls from TSK or with fdisk. We have a disk with a MBR boot sector and two partitions: one Linux and one FAT32.

## Objective

Reproduce the documented solution for DISKO 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic disk analysis
- Unpacking and basic disk analysis (command 2)
- Grep for the flag

## Tools

strings, file, sleuthkit

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/506

**Expected:** Level: Medium
Points: 1
Tags: Challenge Library Exclusive, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Darkraicg492

Description:
Can you find the flag in this disk image? The right one is Linux! One wrong step and its all gone!

Download the disk image here.

Hints:
1. How can you extract/isolate a partition?

### analysis: Unpacking and basic disk analysis

We start by unpacking the disk image and check the disk type Next, we want to examine the partition table. This can be done with either mmls from TSK or with fdisk. We have a disk with a MBR boot sector and two partitions: one Linux and one FAT32.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ gzip -d disko-2.dd.gz
gzip: disko-2.dd: Value too large for defined data type

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ file disko-2.dd
disko-2.dd: DOS/MBR boot sector; partition 1 : ID=0x83, start-CHS (0x0,32,33), end-CHS (0x3,80,13), startsector 2048, 51200 sectors; partition 2 : ID=0xb, start-CHS (0x3,80,14), end-CHS (0x7,100,29), startsector 53248, 65536 sectors
```

### analysis: Unpacking and basic disk analysis (command 2)

We start by unpacking the disk image and check the disk type Next, we want to examine the partition table. This can be done with either mmls from TSK or with fdisk. We have a disk with a MBR boot sector and two partitions: one Linux and one FAT32.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ mmls disko-2.dd
DOS Partition Table
Offset Sector: 0
Units are in 512-byte sectors

      Slot      Start        End          Length       Description
000:  Meta      0000000000   0000000000   0000000001   Primary Table (#0)
001:  -------   0000000000   0000002047   0000002048   Unallocated
002:  000:000   0000002048   0000053247   0000051200   Linux (0x83)
003:  000:001   0000053248   0000118783   0000065536   Win95 FAT32 (0x0b)
004:  -------   0000118784   0000204799   0000086016   Unallocated

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ fdisk -l disko-2.dd
Disk disko-2.dd: 100 MiB, 104857600 bytes, 204800 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x8ef8eaee

Device      Boot Start    End Sectors Size Id Type
disko-2.dd1       2048  53247   51200  25M 83 Linux
disko-2.dd2      53248 118783   65536  32M  b W95 FAT32
```

### flag_recovery: Grep for the flag

If we try to just grep for the flag as in the previous DISKO challenge, we get a lot of flags We need to find the flag in the Linux partition (only).

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ strings -n 8 disko-2.dd | grep picoCTF | head
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ strings -n 8 disko-2.dd | grep picoCTF | wc -l
126
```

### flag_recovery: Get the flag

We can extract parts of the disk image with dd and then grep for strings in the Linux partition only to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_2]
└─$ dd if=disko-2.dd bs=512 skip=2048 count=51200 | strings -n 8 | grep picoCTF
<REDACTED_FLAG>
51200+0 records in
51200+0 records out
26214400 bytes (26 MB, 25 MiB) copied, 0.256569 s, 102 MB/s
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Forensics/DISKO_2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
