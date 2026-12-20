# BabyAllocator — pwnable.tw (500 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA2D7E544F28F8EE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/babyallocator.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babyallocator.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A stripped x86-64 binary compiled with GCC's -fsplit-stack feature, linked against glibc 2.23. The split-stack mechanism uses morestack / morestack_allocate_stack_space from libgcc/generic-morestack.c to dynamically allocate stack segments via mmap when the current segment is exhausted. The binary presents a menu-driven "allocator" interface:

## Concept

A stripped x86-64 binary compiled with GCC's -fsplit-stack feature, linked against glibc 2.23. The split-stack mechanism uses morestack / morestack_allocate_stack_space from libgcc/generic-morestack.c to dynamically allocate stack segments via mmap when the current segment is exhausted. The binary presents a menu-driven "allocator" interface:

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A stripped x86-64 binary compiled with GCC's -fsplit-stack feature, linked against glibc 2.23. The split-stack mechanism uses morestack / morestack_allocate_stack_space from libgcc
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A stripped x86-64 binary compiled with GCC's -fsplit-stack feature, linked against glibc 2.23. The split-stack mechanism uses morestack / morestack_allocate_stack_space from libgcc/generic-morestack.c to dynamically allocate stack segments via mmap when the current segment is exhausted. The binary presents a menu-driven "allocator" interface:

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO            # GOT not writable
  Stack:    No canary
  NX:       NX enabled
  PIE:      No PIE (base 0x3fe000/0x400000)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/babyallocator.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babyallocator.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/babyallocator.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
