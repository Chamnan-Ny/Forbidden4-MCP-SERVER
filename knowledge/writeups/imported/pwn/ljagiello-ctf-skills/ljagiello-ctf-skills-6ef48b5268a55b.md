# Tcache Tear — pwnable.tw (200 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A076EE026483CB50`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/tcache_tear.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/tcache_tear.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A simple heap note program (x86-64, No PIE, Full RELRO, NX, Canary, FORTIFY) built against glibc 2.27 (tcache-enabled). The binary provides four operations: malloc+write, free, info (print name), and exit. The program stores a 0x20-byte "Name" in a BSS buffer at 0x602060, then enters a menu loop with a single heap pointer tracked globally.

## Concept

A simple heap note program (x86-64, No PIE, Full RELRO, NX, Canary, FORTIFY) built against glibc 2.27 (tcache-enabled). The binary provides four operations: malloc+write, free, info (print name), and exit. The program stores a 0x20-byte "Name" in a BSS buffer at 0x602060, then enters a menu loop with a single heap pointer tracked globally.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A simple heap note program (x86-64, No PIE, Full RELRO, NX, Canary, FORTIFY) built against glibc 2.27 (tcache-enabled). The binary provides four operations: malloc+write, free, inf
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A simple heap note program (x86-64, No PIE, Full RELRO, NX, Canary, FORTIFY) built against glibc 2.27 (tcache-enabled). The binary provides four operations: malloc+write, free, info (print name), and exit. The program stores a 0x20-byte "Name" in a BSS buffer at 0x602060, then enters a menu loop with a single heap pointer tracked globally.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO            # GOT not writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE (0x400000)     # fixed addresses in BSS
  FORTIFY:  Enabled
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/tcache_tear.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/tcache_tear.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/tcache_tear.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
