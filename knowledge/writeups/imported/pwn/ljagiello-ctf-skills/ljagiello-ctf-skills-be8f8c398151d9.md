# OmegaGo — pwnable.tw (600 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27F400ACD271A9EC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/omegago.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/omegago.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A simplified Go game (19x19 board) binary (x86-64, No PIE, Partial RELRO, NX, No Canary) linked against glibc 2.23. The player plays black stones (X) against an AI opponent (O). The game supports commands: coordinate moves (e.g. D19), regret (undo last move pair), and surrender. The board state is stored as a 2-bit-per-cell bitmap in BSS, and a history array records pointers to heap-allocated board snapshots for each move.

## Concept

A simplified Go game (19x19 board) binary (x86-64, No PIE, Partial RELRO, NX, No Canary) linked against glibc 2.23. The player plays black stones (X) against an AI opponent (O). The game supports commands: coordinate moves (e.g. D19), regret (undo last move pair), and surrender. The board state is stored as a 2-bit-per-cell bitmap in BSS, and a history array records pointers to heap-allocated board snapshots for each move.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A simplified Go game (19x19 board) binary (x86-64, No PIE, Partial RELRO, NX, No Canary) linked against glibc 2.23. The player plays black stones (X) against an AI opponent (O). Th
- Challenge Overview

## Tools

checksec, file

## Phases

### analysis: Recognize Challenge Overview

A simplified Go game (19x19 board) binary (x86-64, No PIE, Partial RELRO, NX, No Canary) linked against glibc 2.23. The player plays black stones (X) against an AI opponent (O). The game supports commands: coordinate moves (e.g. D19), regret (undo last move pair), and surrender. The board state is stored as a 2-bit-per-cell bitmap in BSS, and a history array records pointers to heap-allocated board snapshots for each move.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
file ./omegago
  ELF 64-bit LSB executable, x86-64, dynamically linked, stripped

checksec:
  Arch:     amd64-64-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    No canary found
  NX:       NX enabled
  PIE:      No PIE (0x400000)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/omegago.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/omegago.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/omegago.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
