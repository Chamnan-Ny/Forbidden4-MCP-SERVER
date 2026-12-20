# Start — pwnable.tw (100 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35CE0E3E78CB664A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/start.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/start.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A tiny hand-written x86-32 assembly program (67 bytes of .text). It prints "Let's start the CTF:", reads up to 60 bytes from stdin into a 20-byte stack buffer, then returns. No libc, no protections — pure raw syscalls on a statically linked, non-stripped ELF.

## Concept

A tiny hand-written x86-32 assembly program (67 bytes of .text). It prints "Let's start the CTF:", reads up to 60 bytes from stdin into a 20-byte stack buffer, then returns. No libc, no protections — pure raw syscalls on a statically linked, non-stripped ELF.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A tiny hand-written x86-32 assembly program (67 bytes of .text). It prints "Let's start the CTF:", reads up to 60 bytes from stdin into a 20-byte stack buffer, then returns. No lib
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A tiny hand-written x86-32 assembly program (67 bytes of .text). It prints "Let's start the CTF:", reads up to 60 bytes from stdin into a 20-byte stack buffer, then returns. No libc, no protections — pure raw syscalls on a statically linked, non-stripped ELF.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    No RELRO
  Stack:    No canary found
  NX:       NX disabled          # stack is RWX
  PIE:      No PIE
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/start.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/start.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/start.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
