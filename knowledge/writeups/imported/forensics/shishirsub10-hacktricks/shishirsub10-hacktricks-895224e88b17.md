# Image Acquisition & Mount

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58791793B2C36D75`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/basic-forensic-methodology/image-acquisition-and-mount.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/image-acquisition-and-mount.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

You can generate a disk image using the ewf tools.

## Concept

You can generate a disk image using the ewf tools.

## Objective

Reproduce the documented solution for Image Acquisition & Mount and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FTK Imager
- EWF
- Errors
- Errors (command 2)

## Tools

file

## Phases

### analysis: FTK Imager

You can download the FTK imager from here.

```bash
ftkimager /dev/sdb evidence --e01 --case-number 1 --evidence-number 1 --description 'A description' --examiner 'Your name'
```

### analysis: EWF

You can generate a disk image using the ewf tools.

```bash
ewfacquire /dev/sdb
#Name: evidence
#Case number: 1
#Description: A description for the case
#Evidence number: 1
#Examiner Name: Your name
#Media type: fixed
#Media characteristics: physical
#File format: encase6
#Compression method: deflate
#Compression level: fast

#Then use default values
#It will generate the disk image in the current directory
```

### analysis: Errors

cannot mount /dev/loop0 read-only in this case you need to use the flags -o ro,norecovery wrong fs type, bad option, bad superblock on /dev/loop0, missing codepage or helper program, or other error. in this case the mount failed due as the offset of the filesystem is different than that of the disk image. You need to find the Sector size and the Start sector: Note that sector size is 512 and start is 2048. Then mount the image like this: {% embed url="https://websec.nl/" %} Learn AWS hacking fro

```bash
fdisk -l disk.img
Disk disk.img: 102 MiB, 106954648 bytes, 208896 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x00495395

Device        Boot Start    End Sectors  Size Id Type
disk.img1       2048 208895  206848  101M  1 FAT12
```

### analysis: Errors (command 2)

cannot mount /dev/loop0 read-only in this case you need to use the flags -o ro,norecovery wrong fs type, bad option, bad superblock on /dev/loop0, missing codepage or helper program, or other error. in this case the mount failed due as the offset of the filesystem is different than that of the disk image. You need to find the Sector size and the Start sector: Note that sector size is 512 and start is 2048. Then mount the image like this: {% embed url="https://websec.nl/" %} Learn AWS hacking fro

```bash
mount disk.img /mnt -o ro,offset=$((2048*512))
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/basic-forensic-methodology/image-acquisition-and-mount.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/image-acquisition-and-mount.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
