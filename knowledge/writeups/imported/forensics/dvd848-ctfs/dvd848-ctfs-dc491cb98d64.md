# Castles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E45F235914BA95DD`
> Repository: Dvd848/CTFs
> Original path: 2019_SunshineCTF/Castles.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Castles.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** 2019 SunshineCTF
**Difficulty:** 

## Description

The flag might be in another castle. A binary file was attached.

## Concept

The flag might be in another castle. A binary file was attached.

## Objective

Reproduce the documented solution for Castles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file, steghide, foremost

## Phases

### exploitation: Solution

Let's inspect the attached file: It's a FAT image file. According to fsck, it contains 7 files, 4 out of them seem to be JPG files. debugfs is unable to list the files, but we can try fls instead: This time we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.jpg. We can try to extract the files using icat, specifying the inode ID: Note: foremost can extract the files as well. Until here it's pretty obvious, this is where

```bash
root@kali:/media/sf_CTFs/sunshine/Castles# file Castles.001
Castles.001: DOS/MBR boot sector, code offset 0x3c+2, OEM-ID "MSDOS5.0", sectors/cluster 4, reserved sectors 4, root entries 512, Media descriptor 0xf8, sectors/FAT 238, sectors/track 63, heads 255, sectors 243712 (volumes > 32 MB), serial number 0xa4c3fb1f, unlabeled, FAT (16 bit)
```

**Expected:** we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.

### exploitation: Solution (command 2)

Let's inspect the attached file: It's a FAT image file. According to fsck, it contains 7 files, 4 out of them seem to be JPG files. debugfs is unable to list the files, but we can try fls instead: This time we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.jpg. We can try to extract the files using icat, specifying the inode ID: Note: foremost can extract the files as well. Until here it's pretty obvious, this is where

```bash
root@kali:/media/sf_CTFs/sunshine/Castles# fsck.vfat Castles.001
fsck.fat 4.1 (2017-01-24)
Castles.001: 7 files, 395/60800 clusters
root@kali:/media/sf_CTFs/sunshine/Castles# fsck.vfat Castles.001 -l
fsck.fat 4.1 (2017-01-24)
Checking file /System Volume Information (SYSTEM~1)
Checking file /Castelo_da_Feira.jpg (CASTEL~1.JPG)
Checking file /Inveraray_Castle.jpg (INVERA~1.JPG)
Checking file /Castello_Di_Amorosa.jpg (CASTEL~2.JPG)
Checking file /Spis_castle.jpg (SPIS_C~1.JPG)
Checking file /System Volume Information/.
Checking file /System Volume Information/..
Checking file /System Volume Information/WPSettings.dat (WPSETT~1.DAT)
Checking file /System Volume Information/IndexerVolumeGuid (INDEXE~1)
Castles.001: 7 files, 395/60800 clusters
```

**Expected:** we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.

### exploitation: Solution (command 3)

Let's inspect the attached file: It's a FAT image file. According to fsck, it contains 7 files, 4 out of them seem to be JPG files. debugfs is unable to list the files, but we can try fls instead: This time we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.jpg. We can try to extract the files using icat, specifying the inode ID: Note: foremost can extract the files as well. Until here it's pretty obvious, this is where

```bash
root@kali:/media/sf_CTFs/sunshine/Castles# debugfs Castles.001
debugfs 1.44.1 (24-Mar-2018)
Checksum errors in superblock!  Retrying...
Castles.001: Bad magic number in super-block while opening filesystem
Castles.001 contains a vfat file system
debugfs:  ls
ls: Filesystem not open
```

**Expected:** we see five distinct JPG files! The * marks deleted files, and there's a file which only exists as a deleted item: AlmostThere.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_SunshineCTF/Castles.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Castles.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
