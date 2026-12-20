# What is SHA1 checksum of image file blk0 mmcblk0.bin ?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FEBE3C568121DB7`
> Repository: siunam321/CTF-Writeups
> Original path: VU-Cyberthon-2023/Digital-Forensics/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Digital-Forensics/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** VU Cyberthon 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for What is SHA1 checksum of image file blk0 mmcblk0.bin ? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a 7zip file, let's unzip it: Then, we can use sha1sum to get it's SHA1 checksum value: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:42(HKT)]
└> file blk0_mmcblk0.7z
blk0_mmcblk0.7z: 7-zip archive data, version 0.4
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:44(HKT)]
└> 7z e blk0_mmcblk0.7z
[...]
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:37(HKT)]
└> file blk0_mmcblk0.bin; ls -lah blk0_mmcblk0.bin 
blk0_mmcblk0.bin: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,0), end-CHS (0x0,0,0), startsector 1, 15269887 sectors, extended partition table (last)
-rw-r--r-- 1 siunam nam 7.3G Jan 15 07:21 blk0_mmcblk0.bin

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a 7zip file, let's unzip it: Then, we can use sha1sum to get it's SHA1 checksum value: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:56(HKT)]
└> sha1sum blk0_mmcblk0.bin
5377521a476be72837053390b24bc167d8f9182c  blk0_mmcblk0.bin
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:44(HKT)]
└> 7z e blk0_mmcblk0.7z
[...]
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:37(HKT)]
└> file blk0_mmcblk0.bin; ls -lah blk0_mmcblk0.bin 
blk0_mmcblk0.bin: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,0), end-CHS (0x0,0,0), startsector 1, 15269887 sectors, extended partition table (last)
-rw-r--r-- 1 siunam nam 7.3G Jan 15 07:21 blk0_mmcblk0.bin

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VU-Cyberthon-2023/Digital-Forensics/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/Digital-Forensics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
