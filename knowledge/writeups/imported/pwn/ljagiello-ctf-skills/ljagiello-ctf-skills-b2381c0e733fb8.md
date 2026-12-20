# Heap Paradise — pwnable.tw (350 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-314F35C47FF2891E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/heap_paradise.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/heap_paradise.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A minimalist heap menu binary (x86-64, Full RELRO, PIE, NX, Canary, FORTIFY) built against glibc 2.23 (no tcache). The menu provides only Allocate, Free, and Exit — no view/print functionality. All allocations are capped at size <= 0x78, restricting everything to the fastbin range. A global pointer array ptr[16] in .bss holds up to 16 allocations (slots are never reused after free).

## Concept

A minimalist heap menu binary (x86-64, Full RELRO, PIE, NX, Canary, FORTIFY) built against glibc 2.23 (no tcache). The menu provides only Allocate, Free, and Exit — no view/print functionality. All allocations are capped at size <= 0x78, restricting everything to the fastbin range. A global pointer array ptr[16] in .bss holds up to 16 allocations (slots are never reused after free).

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A minimalist heap menu binary (x86-64, Full RELRO, PIE, NX, Canary, FORTIFY) built against glibc 2.23 (no tcache). The menu provides only Allocate, Free, and Exit — no view/print f
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A minimalist heap menu binary (x86-64, Full RELRO, PIE, NX, Canary, FORTIFY) built against glibc 2.23 (no tcache). The menu provides only Allocate, Free, and Exit — no view/print functionality. All allocations are capped at size <= 0x78, restricting everything to the fastbin range. A global pointer array ptr[16] in .bss holds up to 16 allocations (slots are never reused after free).

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO         # GOT not writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      PIE enabled
  FORTIFY:  Enabled
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/heap_paradise.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/heap_paradise.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/heap_paradise.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
