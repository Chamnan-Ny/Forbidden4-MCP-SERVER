# Disk,disk,sleuth! II

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A193486EEB8BFB7`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Disk_disk_sleuth_2/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Disk_disk_sleuth_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Installation (on Kali/Debian): apt-get install qemu-kvm Then I just ran qemu-system-x86_64 dds2-alpine.flag.img. The image booted up, and I searched for down-at-the-bottom.txt: <REDACTED_FLAG> Great!

## Concept

Installation (on Kali/Debian): apt-get install qemu-kvm Then I just ran qemu-system-x86_64 dds2-alpine.flag.img. The image booted up, and I searched for down-at-the-bottom.txt: <REDACTED_FLAG> Great!

## Objective

Reproduce the documented solution for Disk,disk,sleuth! II and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Poking around

## Tools

file, autopsy

## Phases

### analysis: Poking around

So just like last time, I ran srch_strings:

Documented artifact:
srch_strings dds2-alpine.flag.img | grep pico
ffffffff81399ccf t pirq_pico_get
ffffffff81399cee t pirq_pico_set
ffffffff820adb46 t pico_router_probe

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Disk_disk_sleuth_2/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Disk_disk_sleuth_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
