# DISKO 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8FE5A0FD9609E49`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Forensics/DISKO_3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/507

## Concept

Challenge link: https://learn.cylabacademy.org/library/507

## Objective

Reproduce the documented solution for DISKO 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic disk analysis
- Check for files in the file system
- Check for files in the file system (command 2)

## Tools

file, sleuthkit

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/507

**Expected:** Level: Medium
Points: 1
Tags: Challenge Library Exclusive, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Darkraicg492

Description:
Can you find the flag in this disk image? This time, its not as plain as you think it is!

Download the disk image here.

Hints:
1. How will you search and extract files in a partition?

### analysis: Unpacking and basic disk analysis

We start by unpacking the disk image and check the disk type We have a disk with a MBR boot sector and a FAT32 file system.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ gzip -d disko-3.dd.gz
gzip: disko-3.dd: Value too large for defined data type

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ file disko-3.dd
disko-3.dd: DOS/MBR boot sector, code offset 0x58+2, OEM-ID "mkfs.fat", Media descriptor 0xf8, sectors/track 32, heads 8, sectors 204800 (volumes > 32 MB), FAT (32 bit), sectors/FAT 1576, serial number 0x49838d0b, unlabeled

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ fdisk -l disko-3.dd
Disk disko-3.dd: 100 MiB, 104857600 bytes, 204800 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x00000000
```

### analysis: Check for files in the file system

We can check for files in the file system with the tool fls from TSK. With the -r parameter, we check recursively There are a lot of files in the log directory so let's grep for files named flag only. The flag file data starts at the meta data address 522628.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ fls disko-3.dd
d/d 4:  log
v/v 3225859:    $MBR
v/v 3225860:    $FAT1
v/v 3225861:    $FAT2
V/V 3225862:    $OrphanFiles

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ fls -r disko-3.dd
d/d 4:  log
+ d/d 22:       private
+ d/d 24:       sysstat
+ d/d 26:       stunnel4
++ r/r 70:      stunnel.log
+ d/d 28:       mysql
+ d/d 30:       inetsim
++ d/d 102:     report
+ d/d 32:       installer
++ d/d 134:     cdebconf
+++ r/r 150:    questions.dat
+++ r/r 152:    templates.dat
++ r/r 136:     Xorg.0.log
++ r/r 138:     partman
++ r/r 140:     syslog
++ r/r 143:     hardware-summary
```

### analysis: Check for files in the file system (command 2)

We can check for files in the file system with the tool fls from TSK. With the -r parameter, we check recursively There are a lot of files in the log directory so let's grep for files named flag only. The flag file data starts at the meta data address 522628.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ fls -r disko-3.dd | grep -i flag
+ r/r 522628:   flag.gz
```

### flag_recovery: Get the flag

We can extract the flag file with icat from TSK and then decompress it to get the flag in plaintext.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ icat disko-3.dd 522628 | gunzip
Here is your flag
<REDACTED_FLAG>
```

### exploitation: Mount solution

Alternatively, we can mount the FAT32 file system and examine the files in it. Create an empty directory to be used as mount point first if needed. Then we can just the get the flag contents Finally, use umount to unmount the file system. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/mount_pt/log]
└─$ gunzip --stdout flag.gz
Here is your flag
<REDACTED_FLAG>
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ sudo mount -o loop disko-3.dd /mnt/mount_pt 
[sudo] password for kali: 

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ cd /mnt/mount_pt                                                       

┌──(kali㉿kali)-[/mnt/mount_pt]
└─$ ls -l 
total 4
drwxr-xr-x 11 root root 3584 Mar 31  2025 log

┌──(kali㉿kali)-[/mnt/mount_pt]
└─$ cd log          

┌──(kali㉿kali)-[/mnt/mount_pt/log]
└─$ ls flag*
flag.gz

### exploitation: Mount solution (command 2)

Alternatively, we can mount the FAT32 file system and examine the files in it. Create an empty directory to be used as mount point first if needed. Then we can just the get the flag contents Finally, use umount to unmount the file system. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/mount_pt/log]
└─$ cd /mnt/hgfs/CTFs/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ sudo umount /mnt/mount_pt

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ sudo mount -o loop disko-3.dd /mnt/mount_pt 
[sudo] password for kali: 

┌──(kali㉿kali)-[/mnt/…/picoCTF/Challenge_Library_Exclusive/Forensics/DISKO_3]
└─$ cd /mnt/mount_pt                                                       

┌──(kali㉿kali)-[/mnt/mount_pt]
└─$ ls -l 
total 4
drwxr-xr-x 11 root root 3584 Mar 31  2025 log

┌──(kali㉿kali)-[/mnt/mount_pt]
└─$ cd log          

┌──(kali㉿kali)-[/mnt/mount_pt/log]
└─$ ls flag*
flag.gz

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Forensics/DISKO_3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Forensics/DISKO_3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
