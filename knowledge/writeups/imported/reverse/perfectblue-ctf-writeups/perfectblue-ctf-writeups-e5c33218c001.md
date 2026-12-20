# hfs-mbr

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CDE01F2FFB6F665`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/hfs-mbr/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/hfs-mbr/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for hfs-mbr.

## Concept

Reproduce the documented solution for hfs-mbr and recover the flag.

## Objective

Reproduce the documented solution for hfs-mbr and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nc hfs-os-01.play.midnightsunctf.se 31337
WARNING: Image format was not specified for '/tmp/tmp.c28Y8A5sMZ' and probing guessed raw.
         Automatically detecting the format is dangerous for raw images, write operations on block 0 will be restricted.
         Specify the 'raw' format explicitly to remove the restrictions.
SeaBIOS (version rel-1.12.1-0-ga5cab58e9a3f-prebuilt.qemu.org)

iPXE (http://ipxe.org) 00:03.0 C980 PCI2.10 PnP PMM+00F91410+00EF1410 C980

Booting from Hard Disk..
.

[HFS SECURE BOOT] Loading  ...
.-. .-.----.----.   .-.   .-.----..----.
| {_} | {_{ {__     |  `.'  | {}  | {}  }
| { } | | .-._} }   | |\ /| | {}  | .-. \
`-' `-`-' `----'    `-' ` `-`----'`-' `-'
Enter the correct password to unlock the Operating System
[HFS_MBR]>
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
seg000:7C21 proc near bootstrap
seg000:7C21 mov     ax, 202h
seg000:7C24 mov     cx, 4
seg000:7C27 xor     dh, dh
seg000:7C29 mov     dl, 80h
seg000:7C2B mov     bx, 7E00h
seg000:7C2E int     13h             ; DISK - READ SECTORS INTO MEMORY
seg000:7C2E                         ; AL = number of sectors to read, CH = track, CL = sector
seg000:7C2E                         ; DH = head, DL = drive, ES:BX -> buffer to fill
seg000:7C2E                         ; Return: CF set on error, AH = status, AL = number of sectors read
seg000:7C30 jmp     bx
seg000:7C30 endp

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Enter the correct password to unlock the Operating System
[HFS_MBR]> sojupwner
sojupwner
Correct password! Press any key to load HFS-OS!
FreeDOS kernel 2042 (build 2042 OEM:0xfd) [compiled May 11 2016]
Kernel compatibility 7.10 - WATCOMC - FAT32 support

(C) Copyright 1995-2012 Pasquale J. Villani and The FreeDOS Project.
All Rights Reserved. This is free software and comes with ABSOLUTELY NO
WARRANTY; you can redistribute it and/or modify it under the terms of the
GNU General Public License as published by the Free Software Foundation;
either version 2, or (at your option) any later version.
C: HD1, Pri[ 1], CHS=    0-1-1, start=     0 MB, size=     9 MB
[HFS SECURE SHELL] Here is your flag for HFS-MBR: <REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/hfs-mbr/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/hfs-mbr/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
