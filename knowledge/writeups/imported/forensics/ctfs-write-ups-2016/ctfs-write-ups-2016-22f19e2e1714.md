# MMA CTF 2nd 2016 : rescue-data-1-deadnas-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3022F46E3CBBD10B`
> Repository: ctfs/write-ups-2016
> Original path: mma-ctf-2nd-2016/forensic/rescue-data-1-deadnas-50/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/mma-ctf-2nd-2016/forensic/rescue-data-1-deadnas-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Mma CTF 2 Nd 2016
**Difficulty:** 

## Description

In Tokyo Westerns CTF Rescue Data1:deadnas it is obvious from the description that this is a RAID recovery problem of some sort. Given three files one of which just contains the words "crashed :-(". Doing 'file' on the remaining disk0 file we get... disk0: x86 boot sector, mkdosfs boot message display, code offset 0x3c, OEM-ID "mkfs.fat", sectors/cluster 4, root entries 512, sectors 2048 (volumes <=32 MB) , Media descriptor 0xf8, sectors/FAT 2, heads 64, serial number 0x867314a9, unlabeled, FAT (12 bit) There are also chunks of apparently good data at intervals throughout the remaining disk0 and disk2 files. In this three disk RAID each physical block contains either data or a XOR product of

## Concept

In Tokyo Westerns CTF Rescue Data1:deadnas it is obvious from the description that this is a RAID recovery problem of some sort. Given three files one of which just contains the words "crashed :-(". Doing 'file' on the remaining disk0 file we get... disk0: x86 boot sector, mkdosfs boot message display, code offset 0x3c, OEM-ID "mkfs.fat", sectors/cluster 4, root entries 512, sectors 2048 (volumes <=32 MB) , Media descriptor 0xf8, sectors/FAT 2, heads 64, serial number 0x867314a9, unlabeled, FAT (12 bit) There are also chunks of apparently good data at intervals throughout the remaining disk0 and disk2 files. In this three disk RAID each physical block contains either data or a XOR product of

## Objective

Reproduce the documented solution for MMA CTF 2nd 2016 : rescue-data-1-deadnas-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

In Tokyo Westerns CTF Rescue Data1:deadnas it is obvious from the description that this is a RAID recovery problem of some sort. Given three files one of which just contains the words "crashed :-(". Doing 'file' on the remaining disk0 file we get... disk0: x86 boot sector, mkdosfs boot message display, code offset 0x3c, OEM-ID "mkfs.fat", sectors/cluster 4, root entries 512, sectors 2048 (volumes > ../wholedisk.img
done

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `mma-ctf-2nd-2016/forensic/rescue-data-1-deadnas-50/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/mma-ctf-2nd-2016/forensic/rescue-data-1-deadnas-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
