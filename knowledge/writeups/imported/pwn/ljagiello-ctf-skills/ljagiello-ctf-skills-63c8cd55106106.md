# Spirited Away — pwnable.tw (300 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79356DDF4658A40B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/spirited_away.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/spirited_away.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 32-bit movie comment survey program (i386, no PIE, Partial RELRO, NX, Stack Canary) built against glibc 2.23. In a loop, the user is asked for name, age, reason, and comment. After each entry, they can choose to leave another comment. A global counter tracks total comments.

## Concept

A 32-bit movie comment survey program (i386, no PIE, Partial RELRO, NX, Stack Canary) built against glibc 2.23. In a loop, the user is asked for name, age, reason, and comment. After each entry, they can choose to leave another comment. A global counter tracks total comments.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 32-bit movie comment survey program (i386, no PIE, Partial RELRO, NX, Stack Canary) built against glibc 2.23. In a loop, the user is asked for name, age, reason, and comment. Aft
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A 32-bit movie comment survey program (i386, no PIE, Partial RELRO, NX, Stack Canary) built against glibc 2.23. In a loop, the user is asked for name, age, reason, and comment. After each entry, they can choose to leave another comment. A global counter tracks total comments.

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
- Path: `ctf-pwn/pwnable-tw/spirited_away.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/spirited_away.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/spirited_away.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
