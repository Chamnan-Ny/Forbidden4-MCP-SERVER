# Re-alloc — pwnable.tw (200 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF5ABB34DAF16BB0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/re_alloc.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/re_alloc.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap menu challenge (x86-64, Partial RELRO, NX, Stack Canary, No PIE, FORTIFY) built against glibc 2.29. The program provides allocate, reallocate, and free operations on two heap slots (heap[0] and heap[1]), using realloc() as the core allocator. The key insight is that realloc(ptr, 0) is equivalent to free(ptr) in glibc 2.29, but the program does not clear the pointer from the heap table — creating a Use-After-Free.

## Concept

A heap menu challenge (x86-64, Partial RELRO, NX, Stack Canary, No PIE, FORTIFY) built against glibc 2.29. The program provides allocate, reallocate, and free operations on two heap slots (heap[0] and heap[1]), using realloc() as the core allocator. The key insight is that realloc(ptr, 0) is equivalent to free(ptr) in glibc 2.29, but the program does not clear the pointer from the heap table — creating a Use-After-Free.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap menu challenge (x86-64, Partial RELRO, NX, Stack Canary, No PIE, FORTIFY) built against glibc 2.29. The program provides allocate, reallocate, and free operations on two hea
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A heap menu challenge (x86-64, Partial RELRO, NX, Stack Canary, No PIE, FORTIFY) built against glibc 2.29. The program provides allocate, reallocate, and free operations on two heap slots (heap[0] and heap[1]), using realloc() as the core allocator. The key insight is that realloc(ptr, 0) is equivalent to free(ptr) in glibc 2.29, but the program does not clear the pointer from the heap table — creating a Use-After-Free.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE (0x400000)
  FORTIFY:  Enabled
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/re_alloc.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/re_alloc.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/re_alloc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
