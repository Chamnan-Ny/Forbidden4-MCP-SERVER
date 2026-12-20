# applestore — pwnable.tw (300 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-256E3C96582644A2`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/applestore.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/applestore.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 32-bit Apple device store simulator (i386, Partial RELRO, NX, Stack Canary, no PIE) built against glibc 2.23. The program maintains a shopping cart as a doubly-linked list of malloc'd device nodes. The user can list devices, add/remove items, view the cart, and checkout. When the cart total reaches exactly $7174, a special "iPhone 8" item is added — but its node lives on the stack, not the heap.

## Concept

A 32-bit Apple device store simulator (i386, Partial RELRO, NX, Stack Canary, no PIE) built against glibc 2.23. The program maintains a shopping cart as a doubly-linked list of malloc'd device nodes. The user can list devices, add/remove items, view the cart, and checkout. When the cart total reaches exactly $7174, a special "iPhone 8" item is added — but its node lives on the stack, not the heap.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 32-bit Apple device store simulator (i386, Partial RELRO, NX, Stack Canary, no PIE) built against glibc 2.23. The program maintains a shopping cart as a doubly-linked list of mal
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A 32-bit Apple device store simulator (i386, Partial RELRO, NX, Stack Canary, no PIE) built against glibc 2.23. The program maintains a shopping cart as a doubly-linked list of malloc'd device nodes. The user can list devices, add/remove items, view the cart, and checkout. When the cart total reaches exactly $7174, a special "iPhone 8" item is added — but its node lives on the stack, not the heap.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE (0x8048000)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/applestore.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/applestore.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/applestore.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
