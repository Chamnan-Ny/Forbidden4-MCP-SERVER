# Sleuthkit Apprentice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBFAFEC8843373B2`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/Sleuthkit_Apprentice.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Sleuthkit_Apprentice.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/300

## Concept

Let's start by unpacking the disk image with gzip -d. Add -k if you want to keep the original input file. Then we can use file to identify the type of image Next we check the partition table with the mmls tool from The Sleuth Kit There are two possible partitions where the flag could be: The Linux partition which starts at sector 2048 The Linux partition which starts at sector 360448

## Objective

Reproduce the documented solution for Sleuthkit Apprentice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic file analysis
- Unpacking and basic file analysis (command 2)
- Unpacking and basic file analysis (command 3)

## Tools

strings, file, sleuthkit

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/300

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2022, Forensics, sleuthkit
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Download this disk image and find the flag.

Note: if you are using the webshell, download and extract the disk image into /tmp not your home directory.
Download compressed disk image

Hints:
(None)

### analysis: Unpacking and basic file analysis

Let's start by unpacking the disk image with gzip -d. Add -k if you want to keep the original input file. Then we can use file to identify the type of image Next we check the partition table with the mmls tool from The Sleuth Kit There are two possible partitions where the flag could be: The Linux partition which starts at sector 2048 The Linux partition which starts at sector 360448

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ gzip -d -k disk.flag.img.gz
gzip: disk.flag.img: Value too large for defined data type
```

### analysis: Unpacking and basic file analysis (command 2)

Let's start by unpacking the disk image with gzip -d. Add -k if you want to keep the original input file. Then we can use file to identify the type of image Next we check the partition table with the mmls tool from The Sleuth Kit There are two possible partitions where the flag could be: The Linux partition which starts at sector 2048 The Linux partition which starts at sector 360448

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ file disk.flag.img
disk.flag.img: DOS/MBR boot sector; partition 1 : ID=0x83, active, start-CHS (0x0,32,33), end-CHS (0xc,223,19), startsector 2048, 204800 sectors; partition 2 : ID=0x82, start-CHS (0xc,223,20), end-CHS (0x16,111,25), startsector 206848, 153600 sectors; partition 3 : ID=0x83, start-CHS (0x16,111,26), end-CHS (0x26,62,24), startsector 360448, 253952 sectors
```

### analysis: Unpacking and basic file analysis (command 3)

Let's start by unpacking the disk image with gzip -d. Add -k if you want to keep the original input file. Then we can use file to identify the type of image Next we check the partition table with the mmls tool from The Sleuth Kit There are two possible partitions where the flag could be: The Linux partition which starts at sector 2048 The Linux partition which starts at sector 360448

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ mmls disk.flag.img
DOS Partition Table
Offset Sector: 0
Units are in 512-byte sectors

      Slot      Start        End          Length       Description
000:  Meta      0000000000   0000000000   0000000001   Primary Table (#0)
001:  -------   0000000000   0000002047   0000002048   Unallocated
002:  000:000   0000002048   0000206847   0000204800   Linux (0x83)
003:  000:001   0000206848   0000360447   0000153600   Linux Swap / Solaris x86 (0x82)
004:  000:002   0000360448   0000614399   0000253952   Linux (0x83)
```

### exploitation: Strings and grep solution

The fastest and easiest solution is to run strings on the unpacked disk image and grep for the flag. However, we need to take text encoding into account and do several tries to find the right encoding, 16-bit big endian in this case.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ strings -n 8 -es disk.flag.img | grep -oE '<REDACTED_FLAG>'

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ strings -n 8 -eS disk.flag.img | grep -oE '<REDACTED_FLAG>'

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ strings -n 8 -eb disk.flag.img | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

### analysis: Mount the partitions

First, let's create a directory to mount the partitions on Next, we mount the first partition

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ sudo mount -r -o loop,offset=$((2048*512)) disk.flag.img /mnt/pico_disk
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ sudo mkdir /mnt/pico_disk
[sudo] password for kali:

### flag_recovery: Search for the flag - part 1

Now we check the contents of the partition Nope, this is the wrong partition.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ pushd .
/mnt/hgfs/CTFs/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice /mnt/hgfs/CTFs/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ cd /mnt/pico_disk 

┌──(kali㉿kali)-[/mnt/pico_disk]
└─$ ls -la               
total 15757
drwxr-xr-x 3 root root    1024 Sep 29  2021 .
drwxr-xr-x 4 root root    4096 Nov  6 11:33 ..
lrwxrwxrwx 1 root root       1 Sep 29  2021 boot -> .
-rw-r--r-- 1 root root  123781 Aug 27  2021 config-virt
-rw-r--r-- 1 root root     398 Sep 29  2021 extlinux.conf
-rw------- 1 root root 5706879 Sep 29  2021 initramfs-virt
-r--r--r-- 1 root root  116112 Sep 29  2021 ldlinux.c32
-r--r--r-- 1 root root   69632 Sep 29  2021 ldlinux.sys
-rw-r--r-- 1 root root  179720 Sep 29  2021 libcom32.c32
-rw-r--r-- 1 root root   23544 Sep 29  2021 libutil.c32
drwx------ 2 root root   12288 Sep 29  2021 lost+found
-rw-r--

### flag_recovery: Search for the flag - part 2

Let's check the next partition instead Assume the name of the flag file name starts with either Flag or flag and search for it with find. Success!

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ sudo umount /mnt/pico_disk

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ sudo mount -r -o offset=$((360448*512)) disk.flag.img /mnt/pico_disk

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ pushd .
/mnt/hgfs/CTFs/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice /mnt/hgfs/CTFs/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ cd /mnt/pico_disk
```

### flag_recovery: Search for the flag - part 2 (command 2)

Let's check the next partition instead Assume the name of the flag file name starts with either Flag or flag and search for it with find. Success!

```bash
┌──(kali㉿kali)-[/mnt/pico_disk]
└─$ sudo find . -name [Ff]lag*
./root/my_folder/flag.uni.txt
```

### flag_recovery: Get the flag

And then we cat the contents of the file to get the flag Finally, we unmount the partition

```bash
┌──(kali㉿kali)-[/mnt/pico_disk]
└─$ sudo cat ./root/my_folder/flag.uni.txt
<REDACTED_FLAG>
```

### flag_recovery: Get the flag (command 2)

And then we cat the contents of the file to get the flag Finally, we unmount the partition

```bash
┌──(kali㉿kali)-[/mnt/pico_disk]
└─$ popd
/mnt/hgfs/CTFs/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ sudo umount /mnt/pico_disk
```

### exploitation: Sleuth Kit solution

Finally, we can use The Sleuth Kit's commands to find the flag. We recursively list all filenames in both partitions with fls and then grep for the flag file Ah, there is a likely flag file /root/my_folder/flag.uni.txt in the second partition. Then we get the contents of the file with icat For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ fls -F -r -o 2048 disk.flag.img | grep [Ff]lag

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Sleuthkit_Apprentice]
└─$ fls -F -r -o 360448 disk.flag.img | grep [Ff]lag
r/r * 2082(realloc):    root/my_folder/flag.txt
r/r 2371:       root/my_folder/flag.uni.txt
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/Sleuthkit_Apprentice.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Sleuthkit_Apprentice.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
