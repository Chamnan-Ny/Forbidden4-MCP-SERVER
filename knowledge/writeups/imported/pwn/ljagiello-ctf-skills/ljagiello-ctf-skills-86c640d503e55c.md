# BabyStack — pwnable.tw (250 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A99F83F8A29DD78`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/babystack.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babystack.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A stripped x86-64 PIE binary with full protections, linked against glibc 2.23. The program implements a simple login/logout menu with a 16-byte random password read from /dev/urandom. The password also serves as a custom "canary" — it must remain intact for the program to return cleanly from main (checked via memcmp against an mmap'd backup). Two helper functions (Login and Copy) share the same stack frame location, enabling a strcpy-based overflow.

## Concept

A stripped x86-64 PIE binary with full protections, linked against glibc 2.23. The program implements a simple login/logout menu with a 16-byte random password read from /dev/urandom. The password also serves as a custom "canary" — it must remain intact for the program to return cleanly from main (checked via memcmp against an mmap'd backup). Two helper functions (Login and Copy) share the same stack frame location, enabling a strcpy-based overflow.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A stripped x86-64 PIE binary with full protections, linked against glibc 2.23. The program implements a simple login/logout menu with a 16-byte random password read from /dev/urand
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A stripped x86-64 PIE binary with full protections, linked against glibc 2.23. The program implements a simple login/logout menu with a 16-byte random password read from /dev/urandom. The password also serves as a custom "canary" — it must remain intact for the program to return cleanly from main (checked via memcmp against an mmap'd backup). Two helper functions (Login and Copy) share the same stack frame location, enabling a strcpy-based overflow.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT not writable
  Stack:    Canary found         # custom canary, not glibc __stack_chk
  NX:       NX enabled
  PIE:      PIE enabled
  FORTIFY:  Enabled
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/babystack.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babystack.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babystack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
