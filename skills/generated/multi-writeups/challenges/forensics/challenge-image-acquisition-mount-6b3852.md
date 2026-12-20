---
id: challenge-image-acquisition-mount-6b3852
name: Image Acquisition & Mount
description: You can generate a disk image using the ewf tools.
category: forensics
triggers: [image acquisition mount, disk_forensics, unknown, image, acquisition, mount]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-895224e88b17
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Image Acquisition & Mount

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-895224e88b17.json` (`TECH-58791793B2C36D75`)
**Source validation:** `imported`

## When to use

- Image Acquisition & Mount
- disk_forensics
- Unknown

## Steps

### 1. FTK Imager

You can download the FTK imager from here.

```bash
ftkimager /dev/sdb evidence --e01 --case-number 1 --evidence-number 1 --description 'A description' --examiner 'Your name'
```

### 2. EWF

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

### 3. Errors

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

### 4. Errors (command 2)

cannot mount /dev/loop0 read-only in this case you need to use the flags -o ro,norecovery wrong fs type, bad option, bad superblock on /dev/loop0, missing codepage or helper program, or other error. in this case the mount failed due as the offset of the filesystem is different than that of the disk image. You need to find the Sector size and the Start sector: Note that sector size is 512 and start is 2048. Then mount the image like this: {% embed url="https://websec.nl/" %} Learn AWS hacking fro

```bash
mount disk.img /mnt -o ro,offset=$((2048*512))
```

## Placeholders to review

`FAT12`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
