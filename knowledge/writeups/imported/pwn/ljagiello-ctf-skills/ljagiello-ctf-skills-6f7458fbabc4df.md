# MnO2 — pwnable.tw (300 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92BEEE2255248A78`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/mno2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/mno2.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 32-bit Linux binary that reads user input with scanf("%s") into a fixed RWX mmap'd region at 0x324F6E4D ("MnO2" in little-endian ASCII). A validation function check() then verifies that the input is a valid chemical formula — every byte must be alphanumeric, and the string must tokenize as a sequence of real periodic-table element symbols (uppercase letter, optional lowercase, optional digits). If the check passes, the program does call eax where eax points to the buffer — executing the input as shellcode.

## Concept

A 32-bit Linux binary that reads user input with scanf("%s") into a fixed RWX mmap'd region at 0x324F6E4D ("MnO2" in little-endian ASCII). A validation function check() then verifies that the input is a valid chemical formula — every byte must be alphanumeric, and the string must tokenize as a sequence of real periodic-table element symbols (uppercase letter, optional lowercase, optional digits). If the check passes, the program does call eax where eax points to the buffer — executing the input as shellcode.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 32-bit Linux binary that reads user input with scanf("%s") into a fixed RWX mmap'd region at 0x324F6E4D ("MnO2" in little-endian ASCII). A validation function check() then verifi
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A 32-bit Linux binary that reads user input with scanf("%s") into a fixed RWX mmap'd region at 0x324F6E4D ("MnO2" in little-endian ASCII). A validation function check() then verifies that the input is a valid chemical formula — every byte must be alphanumeric, and the string must tokenize as a sequence of real periodic-table element symbols (uppercase letter, optional lowercase, optional digits). If the check passes, the program does call eax where eax points to the buffer — executing the input as shellcode.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    Partial RELRO
  Stack:    No canary found
  NX:       NX enabled (but mmap region is RWX)
  PIE:      No PIE
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/mno2.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/mno2.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/mno2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
