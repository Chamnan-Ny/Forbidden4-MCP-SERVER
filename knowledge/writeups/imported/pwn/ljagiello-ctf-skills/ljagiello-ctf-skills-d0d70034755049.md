# Break Out — pwnable.tw (350 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45A1DEA1B82ED436`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/break_out.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/break_out.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A prison management binary (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23 (no tcache). It loads a prisoner database from a colon-separated file, and provides commands to list prisoners, write a note for a prisoner (using realloc), and punish a prisoner (frees the note). The key defense mechanism is secure_read(): it parses /proc/self/maps at startup to build a whitelist of writable regions, and every read() into a note buffer is validated against this whitelist — only writes into the [heap] region are permitted. This means a naive heap overflow can never directly touch libc/GOT/hooks.

## Concept

A prison management binary (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23 (no tcache). It loads a prisoner database from a colon-separated file, and provides commands to list prisoners, write a note for a prisoner (using realloc), and punish a prisoner (frees the note). The key defense mechanism is secure_read(): it parses /proc/self/maps at startup to build a whitelist of writable regions, and every read() into a note buffer is validated against this whitelist — only writes into the [heap] region are permitted. This means a naive heap overflow can never directly touch libc/GOT/hooks.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A prison management binary (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23 (no tcache). It loads a prisoner database from a colon-separated file, and provides
- Challenge Overview

## Tools

checksec, file

## Phases

### analysis: Recognize Challenge Overview

A prison management binary (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23 (no tcache). It loads a prisoner database from a colon-separated file, and provides commands to list prisoners, write a note for a prisoner (using realloc), and punish a prisoner (frees the note). The key defense mechanism is secure_read(): it parses /proc/self/maps at startup to build a whitelist of writable regions, and every read() into a note buffer is validated against this whitelist — only writes into the [heap] region are permitted. This means a naive heap overflow can never directly touch libc/GOT/hooks.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT read-only
  Stack:    Canary found
  NX:       NX enabled
  PIE:      PIE enabled
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/break_out.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/break_out.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/break_out.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
