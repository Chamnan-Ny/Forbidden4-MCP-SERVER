# DEFKTHON CTF: Reversing 400

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44CB3A30D1983980`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/reversing-400/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/reversing-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

_This write-up is made by the HacknamStyle CTF team._ Running file 400.bin gives no useful information: it only detects data. Similarly, strings 400.bin also provides no useful information. Executing binwalk 400.bin to extract possible hidden files reveals a Squashfs filesystem with a DD-WRT signature: So we’re dealing with a DD-WRT firmware image. Using the Firmware Modification Kit and executing extract-firmware.sh 400.bin successfully extracts the filesystem. Now the question is how and where the flag is hidden: 1. Is a special password configured somewhere? grep -ri pass ., nope. 2. Is a flag in plaintext hidden somewhere? grep -ri flag ., YES! In the file rootfs/etc/www we encountered t

## Concept

_This write-up is made by the HacknamStyle CTF team._ Running file 400.bin gives no useful information: it only detects data. Similarly, strings 400.bin also provides no useful information. Executing binwalk 400.bin to extract possible hidden files reveals a Squashfs filesystem with a DD-WRT signature: So we’re dealing with a DD-WRT firmware image. Using the Firmware Modification Kit and executing extract-firmware.sh 400.bin successfully extracts the filesystem. Now the question is how and where the flag is hidden: 1. Is a special password configured somewhere? grep -ri pass ., nope. 2. Is a flag in plaintext hidden somewhere? grep -ri flag ., YES! In the file rootfs/etc/www we encountered t

## Objective

Reproduce the documented solution for DEFKTHON CTF: Reversing 400 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file, binwalk

## Phases

### analysis: Write-up

_This write-up is made by the HacknamStyle CTF team._ Running file 400.bin gives no useful information: it only detects data. Similarly, strings 400.bin also provides no useful information. Executing binwalk 400.bin to extract possible hidden files reveals a Squashfs filesystem with a DD-WRT signature: So we’re dealing with a DD-WRT firmware image. Using the Firmware Modification Kit and executing extract-firmware.sh 400.bin successfully extracts the filesystem. Now the question is how and where

```bash
binwalk 400.bin

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             LZMA compressed data, properties: 0x6D, dictionary size: 8388608 bytes, uncompressed size: 2709328 bytes
851968        0xD0000         Squashfs filesystem, big endian, DD-WRT signature, version 3.0, size: 2787244 bytes,  676 inodes, blocksize: 131072 bytes, created: Sat Jan 11 14:04:28 2014
```

**Expected:** reveals a Squashfs filesystem with a DD-WRT signature: So we’re dealing with a DD-WRT firmware image.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/reversing-400/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/reversing-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
