# WannaHeap — pwnable.tw (400 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DE76E44B038D14B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/wannaheap.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/wannaheap.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A treap (tree-heap) based key-value store binary (x86-64, Full RELRO, PIE, NX, Stack Canary) running on Ubuntu 17.04 with glibc 2.24 — the first glibc version to introduce _IO_vtable_check, and notably without tcache. A seccomp sandbox blocks execve and restricts read to count <= 0x1337, mmap to non-executable pages. No free is implemented. The flag must be read via ORW (open/read/write).

## Concept

A treap (tree-heap) based key-value store binary (x86-64, Full RELRO, PIE, NX, Stack Canary) running on Ubuntu 17.04 with glibc 2.24 — the first glibc version to introduce _IO_vtable_check, and notably without tcache. A seccomp sandbox blocks execve and restricts read to count <= 0x1337, mmap to non-executable pages. No free is implemented. The flag must be read via ORW (open/read/write).

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A treap (tree-heap) based key-value store binary (x86-64, Full RELRO, PIE, NX, Stack Canary) running on Ubuntu 17.04 with glibc 2.24 — the first glibc version to introduce _IO_vtab
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A treap (tree-heap) based key-value store binary (x86-64, Full RELRO, PIE, NX, Stack Canary) running on Ubuntu 17.04 with glibc 2.24 — the first glibc version to introduce _IO_vtable_check, and notably without tcache. A seccomp sandbox blocks execve and restricts read to count <= 0x1337, mmap to non-executable pages. No free is implemented. The flag must be read via ORW (open/read/write).

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT read-only
  Stack:    Canary found
  NX:       NX enabled
  PIE:      PIE enabled
  seccomp:  ALLOW open/read(≤0x1337)/write/close/munmap/mmap(no EXEC)/rt_sigreturn/exit/exit_group
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/wannaheap.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/wannaheap.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/wannaheap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
