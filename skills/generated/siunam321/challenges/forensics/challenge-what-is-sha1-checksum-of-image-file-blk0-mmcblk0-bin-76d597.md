---
id: challenge-what-is-sha1-checksum-of-image-file-blk0-mmcblk0-bin-76d597
name: What is SHA1 checksum of image file blk0 mmcblk0.bin ?
description: Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: forensics
triggers: [what is sha1 checksum of image file blk0 mmcblk0.bin, disk_forensics, vu cyberthon 2023, what, sha1, checksum, image, file, blk0, mmcblk0.bin]
tools: [file]
artifacts: [.7z]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-af5dbadb65c4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# What is SHA1 checksum of image file blk0 mmcblk0.bin ?

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-af5dbadb65c4.json` (`TECH-7FEBE3C568121DB7`)
**Source validation:** `imported`

## When to use

- What is SHA1 checksum of image file blk0 mmcblk0.bin ?
- disk_forensics
- VU Cyberthon 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a 7zip file, let's unzip it: Then, we can use sha1sum to get it's SHA1 checksum value: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:42(HKT)]
└> file blk0_mmcblk0.7z
blk0_mmcblk0.7z: 7-zip archive data, version 0.4
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:44(HKT)] └> 7z e blk0_mmcblk0.7z [...] ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:37(HKT)] └> file blk0_mmcblk0.bin; ls -lah blk0_mmcblk0.bin blk0_mmcblk0.bin: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,0), end-CHS (0x0,0,0), startsector 1, 15269887 sectors, extended partition table (last) -rw-r--r-- 1 siunam nam 7.3G Jan 15 07:21 blk0_mmcblk0.bin

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a 7zip file, let's unzip it: Then, we can use sha1sum to get it's SHA1 checksum value: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:56(HKT)]
└> sha1sum blk0_mmcblk0.bin
5377521a476be72837053390b24bc167d8f9182c  blk0_mmcblk0.bin
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:18:44(HKT)] └> 7z e blk0_mmcblk0.7z [...] ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Digital-Forensics)-[2023.02.25|16:23:37(HKT)] └> file blk0_mmcblk0.bin; ls -lah blk0_mmcblk0.bin blk0_mmcblk0.bin: DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,0), end-CHS (0x0,0,0), startsector 1, 15269887 sectors, extended partition table (last) -rw-r--r-- 1 siunam nam 7.3G Jan 15 07:21 blk0_mmcblk0.bin

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
