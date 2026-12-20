# Death Note — pwnable.tw (300 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFC666BD4FAEF26E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/death_note.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/death_note.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A simple note management binary (i386, no PIE, Partial RELRO, NX nominally enabled but heap is executable due to missing PT_GNU_STACK header → READ_IMPLIES_EXEC on the old remote kernel). The program lets the user add, show, and delete notes stored in a global array. Input content is filtered to only allow printable ASCII bytes (0x20–0x7e).

## Concept

A simple note management binary (i386, no PIE, Partial RELRO, NX nominally enabled but heap is executable due to missing PT_GNU_STACK header → READ_IMPLIES_EXEC on the old remote kernel). The program lets the user add, show, and delete notes stored in a global array. Input content is filtered to only allow printable ASCII bytes (0x20–0x7e).

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A simple note management binary (i386, no PIE, Partial RELRO, NX nominally enabled but heap is executable due to missing PT_GNU_STACK header → READ_IMPLIES_EXEC on the old remote k
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A simple note management binary (i386, no PIE, Partial RELRO, NX nominally enabled but heap is executable due to missing PT_GNU_STACK header → READ_IMPLIES_EXEC on the old remote kernel). The program lets the user add, show, and delete notes stored in a global array. Input content is filtered to only allow printable ASCII bytes (0x20–0x7e).

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    Canary found
  NX:       NX enabled           # but heap is executable (READ_IMPLIES_EXEC)
  PIE:      No PIE
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/death_note.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/death_note.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/death_note.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
