# MMA-CTF-2015: this-program-cannot-run-in-dos-mode-80

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE99ABB3F37EE14F`
> Repository: ctfs/write-ups-2015
> Original path: mma-ctf-2015/reverse/this-program-cannot-run-in-dos-mode-80/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/reverse/this-program-cannot-run-in-dos-mode-80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

by polym Keywords: Windows DOS Executable Broken Header We are given a zip, which we extract to get a Windows DOS program: If we try to analyze it either with pedump or radare2, we get an error or no legible functions: Looking at the hexdump using hexedit, we can see whats wrong: The MZ Header / DOS Stub usually contains the start of the PE Header (Bytes 0x3C-0x3F), but we only see 00 00 00 00 - which means somebody nulled /erased it! We quickly fix that by finding the start of the PE Header (It begins with PE), which is at offset E8 and change it accordingly as seen in this dhex (diff two binaries) output: Now we can run pedump or analyze the binary with radare2 and find a string using the

## Concept

by polym Keywords: Windows DOS Executable Broken Header We are given a zip, which we extract to get a Windows DOS program: If we try to analyze it either with pedump or radare2, we get an error or no legible functions: Looking at the hexdump using hexedit, we can see whats wrong: The MZ Header / DOS Stub usually contains the start of the PE Header (Bytes 0x3C-0x3F), but we only see 00 00 00 00 - which means somebody nulled /erased it! We quickly fix that by finding the start of the PE Header (It begins with PE), which is at offset E8 and change it accordingly as seen in this dhex (diff two binaries) output: Now we can run pedump or analyze the binary with radare2 and find a string using the

## Objective

Reproduce the documented solution for MMA-CTF-2015: this-program-cannot-run-in-dos-mode-80 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, radare2

## Phases

### analysis: Write-up

by polym Keywords: Windows DOS Executable Broken Header We are given a zip, which we extract to get a Windows DOS program: If we try to analyze it either with pedump or radare2, we get an error or no legible functions: Looking at the hexdump using hexedit, we can see whats wrong: The MZ Header / DOS Stub usually contains the start of the PE Header (Bytes 0x3C-0x3F), but we only see 00 00 00 00 - which means somebody nulled /erased it! We quickly fix that by finding the start of the PE Header (It

```bash
file cannotberun-6a3060f21f87f69f3f67d3077aff51be92db0a71e9d5721aa9e37073abd12b7e
cannotberun-6a3060f21f87f69f3f67d3077aff51be92db0a71e9d5721aa9e37073abd12b7e: Zip archive data, at least v2.0 to extract
7z x cannotberun-6a3060f21f87f69f3f67d3077aff51be92db0a71e9d5721aa9e37073abd12b7e

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,1 CPU)

Processing archive: cannotberun-6a3060f21f87f69f3f67d3077aff51be92db0a71e9d5721aa9e37073abd12b7e

Extracting  cannotberun

Everything is Ok

Size:       7680
Compressed: 3439
file cannotberun
cannotberun: MS-DOS executable
```

**Expected:** $ pedump cannotberun

=== MZ Header ===

                     signature:                     "MZ"
           bytes_in_last_block:        144          0x90
[...]
                        lfanew:          0             0
[?] invalid DOS stub size -64

### analysis: Write-up (command 2)

by polym Keywords: Windows DOS Executable Broken Header We are given a zip, which we extract to get a Windows DOS program: If we try to analyze it either with pedump or radare2, we get an error or no legible functions: Looking at the hexdump using hexedit, we can see whats wrong: The MZ Header / DOS Stub usually contains the start of the PE Header (Bytes 0x3C-0x3F), but we only see 00 00 00 00 - which means somebody nulled /erased it! We quickly fix that by finding the start of the PE Header (It

```bash
echo 376133356878623971383166736736 | sed 's/\\x//g' | xxd -r -p && echo
7a35hxb9q81fsg6
```

**Expected:** $ pedump cannotberun

=== MZ Header ===

                     signature:                     "MZ"
           bytes_in_last_block:        144          0x90
[...]
                        lfanew:          0             0
[?] invalid DOS stub size -64

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `mma-ctf-2015/reverse/this-program-cannot-run-in-dos-mode-80/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/reverse/this-program-cannot-run-in-dos-mode-80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
