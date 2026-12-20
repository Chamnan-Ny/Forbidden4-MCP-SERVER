# OpenToAll CTF 2015: Catz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC08692B2D42949E`
> Repository: ctfs/write-ups-2015
> Original path: opentoall-ctf-2015/forensics/catz/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/catz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Opentoall CTF 2015
**Difficulty:** 

## Description

by c0riolis In this challenge we are given a bzip2 file. After extracting it, we get an ext4 filesystem. After mounting it, the only thing we have is some pictures of cats. Unfortunately, none of them gives us the flag. Let's check if we can recover some deleted files with extundelete. So we recovered two files and checking their content gives us the flag :).

## Concept

by c0riolis In this challenge we are given a bzip2 file. After extracting it, we get an ext4 filesystem. After mounting it, the only thing we have is some pictures of cats. Unfortunately, none of them gives us the flag. Let's check if we can recover some deleted files with extundelete. So we recovered two files and checking their content gives us the flag :).

## Objective

Reproduce the documented solution for OpenToAll CTF 2015: Catz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

by c0riolis In this challenge we are given a bzip2 file. After extracting it, we get an ext4 filesystem. After mounting it, the only thing we have is some pictures of cats. Unfortunately, none of them gives us the flag. Let's check if we can recover some deleted files with extundelete. So we recovered two files and checking their content gives us the flag :).

```bash
tar -xvf d17c5ed999bc505ec80e64c714c6d965.tar.bz2
catz.img
file catz.img
catz.img: Linux rev 1.0 ext4 filesystem data, UUID=2d362e1b-69ae-4137-bdbb-4fde2775ac91 (extents) (huge files)
```

**Expected:** gives us the flag.

### analysis: Write-up (command 2)

by c0riolis In this challenge we are given a bzip2 file. After extracting it, we get an ext4 filesystem. After mounting it, the only thing we have is some pictures of cats. Unfortunately, none of them gives us the flag. Let's check if we can recover some deleted files with extundelete. So we recovered two files and checking their content gives us the flag :).

```bash
extundelete --restore-all catz.img
NOTICE: Extended attributes are not restored.
Loading filesystem metadata ... 2 groups loaded.
Loading journal descriptors ... 146 descriptors loaded.
Searching for recoverable inodes in directory / ...
2 recoverable inodes found.
Looking through the directory structure for deleted files ...
1 recoverable inodes still lost.
ls -Alh RECOVERED_FILES
total 16K
-rw-r--r-- 1 coriolis coriolis  54 Mar  9 16:52 .cat.jpg
-rw-r--r-- 1 coriolis coriolis 12K Mar  9 16:52 file.17
```

**Expected:** gives us the flag.

### analysis: Write-up (command 3)

by c0riolis In this challenge we are given a bzip2 file. After extracting it, we get an ext4 filesystem. After mounting it, the only thing we have is some pictures of cats. Unfortunately, none of them gives us the flag. Let's check if we can recover some deleted files with extundelete. So we recovered two files and checking their content gives us the flag :).

```bash
cat RECOVERED_FILES/.cat.jpg
<REDACTED_FLAG>
```

**Expected:** gives us the flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `opentoall-ctf-2015/forensics/catz/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/catz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
