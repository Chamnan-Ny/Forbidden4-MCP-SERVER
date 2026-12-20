# Alive Note — pwnable.tw (350 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-941D9BCE5E32F8FC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/alive_note.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/alive_note.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 32-bit i386 note-taking binary (No PIE, Partial RELRO, Stack Canary, NX disabled / RWX heap). The player can add, show, and delete "names" stored in a notes array. Each name is strdup()'d to the heap (max 8 bytes), and its content is validated to be alphanumeric + space only. An upgrade from the "Death Note" challenge — same GOT overwrite via negative index, but with a much stricter character set.

## Concept

A 32-bit i386 note-taking binary (No PIE, Partial RELRO, Stack Canary, NX disabled / RWX heap). The player can add, show, and delete "names" stored in a notes array. Each name is strdup()'d to the heap (max 8 bytes), and its content is validated to be alphanumeric + space only. An upgrade from the "Death Note" challenge — same GOT overwrite via negative index, but with a much stricter character set.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 32-bit i386 note-taking binary (No PIE, Partial RELRO, Stack Canary, NX disabled / RWX heap). The player can add, show, and delete "names" stored in a notes array. Each name is s
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A 32-bit i386 note-taking binary (No PIE, Partial RELRO, Stack Canary, NX disabled / RWX heap). The player can add, show, and delete "names" stored in a notes array. Each name is strdup()'d to the heap (max 8 bytes), and its content is validated to be alphanumeric + space only. An upgrade from the "Death Note" challenge — same GOT overwrite via negative index, but with a much stricter character set.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    Canary found
  NX:       NX unknown           # GNU_STACK missing
  PIE:      No PIE (0x8048000)
  RWX:      Has RWX segments     # READ_IMPLIES_EXEC → heap is executable
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/alive_note.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/alive_note.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/alive_note.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
