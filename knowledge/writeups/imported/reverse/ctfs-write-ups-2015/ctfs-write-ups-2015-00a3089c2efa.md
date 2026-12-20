# EKOPARTY PRE-CTF 2015: MOV

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B682E2953B9F726B`
> Repository: ctfs/write-ups-2015
> Original path: ekoparty-pre-ctf-2015/rev/mov/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/rev/mov/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

by polym Keywords: i386 32 Bit Linux Executable Obfuscation movfuscator We are given a zip that contains a 32 Bit Linux Executable: If we open the binary in radare2 and have a look at the entry function, we see something weird: We pretty much only see mov instructions. Upon further research, we find out that this executable has been compiled with an obfuscator called the movfuscator, which results in the executable consisting only of mov instructions. If we open the radare2 Strings HUD, we can see some interesting strings, though: We jump to the Xref of the string str.CongratsnThis_is_the_flag_you_are_looking_for:_EKOsn and see the following: We can see a printf call, so we set a hardware br

## Concept

by polym Keywords: i386 32 Bit Linux Executable Obfuscation movfuscator We are given a zip that contains a 32 Bit Linux Executable: If we open the binary in radare2 and have a look at the entry function, we see something weird: We pretty much only see mov instructions. Upon further research, we find out that this executable has been compiled with an obfuscator called the movfuscator, which results in the executable consisting only of mov instructions. If we open the radare2 Strings HUD, we can see some interesting strings, though: We jump to the Xref of the string str.CongratsnThis_is_the_flag_you_are_looking_for:_EKOsn and see the following: We can see a printf call, so we set a hardware br

## Objective

Reproduce the documented solution for EKOPARTY PRE-CTF 2015: MOV and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

gdb, strings, file, radare2

## Phases

### analysis: Write-up

by polym Keywords: i386 32 Bit Linux Executable Obfuscation movfuscator We are given a zip that contains a 32 Bit Linux Executable: If we open the binary in radare2 and have a look at the entry function, we see something weird: We pretty much only see mov instructions. Upon further research, we find out that this executable has been compiled with an obfuscator called the movfuscator, which results in the executable consisting only of mov instructions. If we open the radare2 Strings HUD, we can s

```bash
file reversing100.zip
reversing100.zip: Zip archive data, at least v2.0 to extract
7z x reversing100.zip

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,1 CPU)

Processing archive: reversing100.zip

Extracting  MOV

Everything is Ok

Size:       5954312
Compressed: 1154919
file MOV
MOV: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), stripped
```

**Expected:** we see something weird: We pretty much only see mov instructions.

### analysis: Write-up (command 2)

by polym Keywords: i386 32 Bit Linux Executable Obfuscation movfuscator We are given a zip that contains a 32 Bit Linux Executable: If we open the binary in radare2 and have a look at the entry function, we see something weird: We pretty much only see mov instructions. Upon further research, we find out that this executable has been compiled with an obfuscator called the movfuscator, which results in the executable consisting only of mov instructions. If we open the radare2 Strings HUD, we can s

```bash
chmod u+x MOV
./MOV
        __                              __
  ____ |  | ______ ___________ ________/  |_ ___.__.
_/ __ \|  |/ /  _ \\____ \__  \\_  __ \   __ )  |_> > __ \|  | \/|  |  \___  |
 \___  >__|_ \____/|   __(____  /__|   |__|  / ____|
     \/     \/     |__|       \/             \/

Processing...
Error
```

**Expected:** we see something weird: We pretty much only see mov instructions.

### analysis: Write-up (command 3)

by polym Keywords: i386 32 Bit Linux Executable Obfuscation movfuscator We are given a zip that contains a 32 Bit Linux Executable: If we open the binary in radare2 and have a look at the entry function, we see something weird: We pretty much only see mov instructions. Upon further research, we find out that this executable has been compiled with an obfuscator called the movfuscator, which results in the executable consisting only of mov instructions. If we open the radare2 Strings HUD, we can s

```c
printf("Congrats\nThis is the flag you are looking for: <REDACTED_FLAG>", $esp);
```

**Expected:** we see something weird: We pretty much only see mov instructions.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ekoparty-pre-ctf-2015/rev/mov/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/rev/mov/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
