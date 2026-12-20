# ASIS Quals CTF 2015: Keka Bomb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC2C658E355EDA94`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/forensic/keka-bomb/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/keka-bomb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym We extract the given xz compressed file to find a 7-zip archive: Inside the archive, we see a bunch of very big files named 001.7z to 016.7z: Unzipping this file right away looks like a trap - it is a bomb that explodes your hard drive space usage! However, we see a file that differs in the CRC: Lets extract 013.7z to find another bomb (I made an alias for the above command, 7zl): Extract the archive with the unique CRC, remove the last archive and rinse and repeat! The remaining file bomb_08 mostly contains of 0-bytes: The part beginning at 7d000000 is the flag, which we can print using strings -a: The flag is <REDACTED_FLAG>!

## Concept

by polym We extract the given xz compressed file to find a 7-zip archive: Inside the archive, we see a bunch of very big files named 001.7z to 016.7z: Unzipping this file right away looks like a trap - it is a bomb that explodes your hard drive space usage! However, we see a file that differs in the CRC: Lets extract 013.7z to find another bomb (I made an alias for the above command, 7zl): Extract the archive with the unique CRC, remove the last archive and rinse and repeat! The remaining file bomb_08 mostly contains of 0-bytes: The part beginning at 7d000000 is the flag, which we can print using strings -a: The flag is <REDACTED_FLAG>!

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Keka Bomb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

by polym We extract the given xz compressed file to find a 7-zip archive: Inside the archive, we see a bunch of very big files named 001.7z to 016.7z: Unzipping this file right away looks like a trap - it is a bomb that explodes your hard drive space usage! However, we see a file that differs in the CRC: Lets extract 013.7z to find another bomb (I made an alias for the above command, 7zl): Extract the archive with the unique CRC, remove the last archive and rinse and repeat! The remaining file b

```bash
+bash-4.3$ file keka_bomb_9e0f1863259c578f3231b5cfbc10e258
keka_bomb_9e0f1863259c578f3231b5cfbc10e258: xz compressed data
+bash-4.3$ mv keka_bomb_9e0f1863259c578f3231b5cfbc10e258{,.xz}
+bash-4.3$ unxz keka_bomb_9e0f1863259c578f3231b5cfbc10e258.xz
+bash-4.3$ file keka_bomb_9e0f1863259c578f3231b5cfbc10e258
keka_bomb_9e0f1863259c578f3231b5cfbc10e258: 7-zip archive data, version 0.3
```

**Expected:** we see a bunch of very big files named 001.

### analysis: Write-up (command 2)

by polym We extract the given xz compressed file to find a 7-zip archive: Inside the archive, we see a bunch of very big files named 001.7z to 016.7z: Unzipping this file right away looks like a trap - it is a bomb that explodes your hard drive space usage! However, we see a file that differs in the CRC: Lets extract 013.7z to find another bomb (I made an alias for the above command, 7zl): Extract the archive with the unique CRC, remove the last archive and rinse and repeat! The remaining file b

```bash
+bash-4.3$ 7z l keka_bomb_9e0f1863259c578f3231b5cfbc10e258

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Listing archive: keka_bomb_9e0f1863259c578f3231b5cfbc10e258

--
Path = keka_bomb_9e0f1863259c578f3231b5cfbc10e258
Type = 7z
Method = LZMA
Solid = -
Blocks = 16
Physical Size = 9508910
Headers Size = 210

   Date      Time    Attr         Size   Compressed  Name
   ------------------- ----- ------------ ------------  ------------------------
   2015-04-30 03:46:35 ....A   4194304000       594004  001.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  002.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  003.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  004.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  005.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  006.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  007.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  008.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  009.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  010.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  011.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  012.7z
   2015-04-30 03:46:35 ....A   4194304000       598640  013.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  014.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  015.7z
   2015-04-30 03:46:35 ....A   4194304000       594004  016.7z
   ------------------- ----- ------------ ------------  ------------------------
                              67108864000      9508700  16 files, 0 folders
```

**Expected:** we see a bunch of very big files named 001.

### analysis: Write-up (command 3)

by polym We extract the given xz compressed file to find a 7-zip archive: Inside the archive, we see a bunch of very big files named 001.7z to 016.7z: Unzipping this file right away looks like a trap - it is a bomb that explodes your hard drive space usage! However, we see a file that differs in the CRC: Lets extract 013.7z to find another bomb (I made an alias for the above command, 7zl): Extract the archive with the unique CRC, remove the last archive and rinse and repeat! The remaining file b

```bash
7z -slt l keka_bomb_9e0f1863259c578f3231b5cfbc10e258.zip | tail -n+17 | sed ':a;N;$!ba;s/\n/ /g' | sed 's/  /\n/g' | sort -k20
Path = 013.7z Size = 4194304000 Packed Size = 598640 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = 36EB76E2 Encrypted = - Method = LZMA:24 Block = 12
Path = 001.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 0
Path = 002.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 1
Path = 011.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 10
Path = 012.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 11
Path = 014.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 13
Path = 015.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 14
Path = 016.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 15
Path = 003.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 2
Path = 004.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 3
Path = 005.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 4
Path = 006.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 5
Path = 007.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 6
Path = 008.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 7
Path = 009.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 8
Path = 010.7z Size = 4194304000 Packed Size = 594004 Modified = 2015-04-30 03:46:35 Attributes = ....A CRC = ED145EFF Encrypted = - Method = LZMA:24 Block = 9
```

**Expected:** we see a bunch of very big files named 001.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/forensic/keka-bomb/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/keka-bomb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
