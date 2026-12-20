# rare mount

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33DEDC9768D3F98C`
> Repository: Dvd848/CTFs
> Original path: 2018_35C3_Junior/rare_mount.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_35C3_Junior/rare_mount.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2018 35 C 3 Junior
**Difficulty:** 

## Description

Little or big, we do not care! A binary file was attached.

## Concept

Little or big, we do not care! A binary file was attached.

## Objective

Reproduce the documented solution for rare mount and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

file, binwalk

## Phases

### exploitation: Solution:

Let's inspect the binary: So this might be a JFFS2 filesystem. Searching for a way to mount the filesystem, I found this link. Copied their script and tried it out: Continued searching and found this: A linux utility called "jffs2dump" which is part of the "mtd" package. If you don't have the mtd utilities in your Linux system, do a search in google for "mtd". Download, build, and install. You will use jffs2dump to convert the big endian image to an image that is of little endian. If you don't,

```bash
root@kali:/media/sf_CTFs/35c3ctf/rare_mount# file ffbde7acedff79aa36f0f5518aad92d3-rare-fs.bin
ffbde7acedff79aa36f0f5518aad92d3-rare-fs.bin: data
root@kali:/media/sf_CTFs/35c3ctf/rare_mount# binwalk ffbde7acedff79aa36f0f5518aad92d3-rare-fs.bin

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JFFS2 filesystem, big endian
```

### exploitation: Solution: (command 2)

Let's inspect the binary: So this might be a JFFS2 filesystem. Searching for a way to mount the filesystem, I found this link. Copied their script and tried it out: Continued searching and found this: A linux utility called "jffs2dump" which is part of the "mtd" package. If you don't have the mtd utilities in your Linux system, do a search in google for "mtd". Download, build, and install. You will use jffs2dump to convert the big endian image to an image that is of little endian. If you don't,

```bash
root@kali:/media/sf_CTFs/35c3ctf/rare_mount# ./mount.sh ffbde7acedff79aa36f0f5518aad92d3-rare-fs.bin /mnt/m 256
17152+0 records in
17152+0 records out
8781824 bytes (8.8 MB, 8.4 MiB) copied, 1.28533 s, 6.8 MB/s
mount: /mnt/m: can't read superblock on /dev/mtdblock0.
```

### exploitation: Solution: (command 3)

Let's inspect the binary: So this might be a JFFS2 filesystem. Searching for a way to mount the filesystem, I found this link. Copied their script and tried it out: Continued searching and found this: A linux utility called "jffs2dump" which is part of the "mtd" package. If you don't have the mtd utilities in your Linux system, do a search in google for "mtd". Download, build, and install. You will use jffs2dump to convert the big endian image to an image that is of little endian. If you don't,

```bash
root@kali:/media/sf_CTFs/35c3ctf/rare_mount# jffs2dump -r -e rare-fs-le.bin -b ffbde7acedff79aa36f0f5518aad92d3-rare-fs.bin
root@kali:/media/sf_CTFs/35c3ctf/rare_mount# ./mount.sh rare-fs-le.bin /mnt/m 256
17152+0 records in
17152+0 records out
8781824 bytes (8.8 MB, 8.4 MiB) copied, 1.28779 s, 6.8 MB/s
Successfully mounted rare-fs-le.bin on /mnt/m
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_35C3_Junior/rare_mount.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_35C3_Junior/rare_mount.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
