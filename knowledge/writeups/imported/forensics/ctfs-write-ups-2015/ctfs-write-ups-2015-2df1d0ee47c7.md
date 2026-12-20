# OpenToAll CTF 2015: Gone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44E00557F61BE798`
> Repository: ctfs/write-ups-2015
> Original path: opentoall-ctf-2015/forensics/gone/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/gone/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Opentoall CTF 2015
**Difficulty:** 

## Description

by c0riolis We are given a bzip2 file. Let's extract it first. So now we have an ext4 filesystem. However, if we mount it there is nothing inside. Using extundelete on it reveal that the filesystem is corrupted. Let's try to repair it using fsck: Now if we mount it, we get some interesting files: The fil.enc file seems to be an openssl encrypted file according to binwalk while the AE5 file is clearly a hint about the encryption algorithm and probably the key. Decrypting it with various AES algorithms leads us to a valid png file : Opening it gives us the flag:

## Concept

by c0riolis We are given a bzip2 file. Let's extract it first. So now we have an ext4 filesystem. However, if we mount it there is nothing inside. Using extundelete on it reveal that the filesystem is corrupted. Let's try to repair it using fsck: Now if we mount it, we get some interesting files: The fil.enc file seems to be an openssl encrypted file according to binwalk while the AE5 file is clearly a hint about the encryption algorithm and probably the key. Decrypting it with various AES algorithms leads us to a valid png file : Opening it gives us the flag:

## Objective

Reproduce the documented solution for OpenToAll CTF 2015: Gone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, binwalk, openssl

## Phases

### analysis: Write-up

by c0riolis We are given a bzip2 file. Let's extract it first. So now we have an ext4 filesystem. However, if we mount it there is nothing inside. Using extundelete on it reveal that the filesystem is corrupted. Let's try to repair it using fsck: Now if we mount it, we get some interesting files: The fil.enc file seems to be an openssl encrypted file according to binwalk while the AE5 file is clearly a hint about the encryption algorithm and probably the key. Decrypting it with various AES algor

```bash
tar -xvf gone.img.tar.bz2
1fdb86c25131bb3aa247bada29b29115.img
file 1fdb86c25131bb3aa247bada29b29115.img
1fdb86c25131bb3aa247bada29b29115.img: Linux rev 1.0 ext4 filesystem data, UUID=1385df22-b2ce-4b4f-858e-79ae1932ca1a (extents) (huge files)
```

**Expected:** reveal that the filesystem is corrupted.

**Fallback:** if we mount it there is nothing inside.

### analysis: Write-up (command 2)

by c0riolis We are given a bzip2 file. Let's extract it first. So now we have an ext4 filesystem. However, if we mount it there is nothing inside. Using extundelete on it reveal that the filesystem is corrupted. Let's try to repair it using fsck: Now if we mount it, we get some interesting files: The fil.enc file seems to be an openssl encrypted file according to binwalk while the AE5 file is clearly a hint about the encryption algorithm and probably the key. Decrypting it with various AES algor

```bash
extundelete 1fdb86c25131bb3aa247bada29b29115.img
No action specified; implying --superblock.
extundelete: The ext2 superblock is corrupt when trying to open filesystem 1fdb86c25131bb3aa247bada29b29115.img
```

**Expected:** reveal that the filesystem is corrupted.

**Fallback:** if we mount it there is nothing inside.

### analysis: Write-up (command 3)

by c0riolis We are given a bzip2 file. Let's extract it first. So now we have an ext4 filesystem. However, if we mount it there is nothing inside. Using extundelete on it reveal that the filesystem is corrupted. Let's try to repair it using fsck: Now if we mount it, we get some interesting files: The fil.enc file seems to be an openssl encrypted file according to binwalk while the AE5 file is clearly a hint about the encryption algorithm and probably the key. Decrypting it with various AES algor

```bash
fsck.ext4 1fdb86c25131bb3aa247bada29b29115.img
e2fsck 1.42.12 (29-Aug-2014)
ext2fs_open2: The ext2 superblock is corrupt
fsck.ext4: Superblock invalid, trying backup blocks...
1fdb86c25131bb3aa247bada29b29115.img was not cleanly unmounted, check forced.
Pass 1: Checking inodes, blocks, and sizes
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Pass 4: Checking reference counts
Pass 5: Checking group summary information
Free blocks count wrong for group #0 (6789, counted=488).
Fix? yes
Free blocks count wrong for group #1 (2006, counted=228).
Fix? yes
Free blocks count wrong (8795, counted=716).
Fix? yes
Free inodes count wrong for group #0 (1269, counted=1262).
Fix? yes
Free inodes count wrong (2549, counted=2542).
Fix? yes

1fdb86c25131bb3aa247bada29b29115.img: ***** FILE SYSTEM WAS MODIFIED *****
1fdb86c25131bb3aa247bada29b29115.img: 18/2560 files (11.1% non-contiguous), 9524/10240 blocks
```

**Expected:** reveal that the filesystem is corrupted.

**Fallback:** if we mount it there is nothing inside.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `opentoall-ctf-2015/forensics/gone/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/gone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
