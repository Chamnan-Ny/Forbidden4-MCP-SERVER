# Ghost Party — pwnable.tw (400 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2138B66E853B9C2`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/ghost_party.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/ghost_party.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A C++ ghost management program (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. Source code (ghostparty.cpp) is provided. The player manages a vector ghostlist of polymorphic ghost objects — 10 ghost subclasses (Werewolf, Devil, Zombie, Skull, Mummy, Dullahan, Vampire, Yuki-onna, Kasa-obake, Alan). Each has a vtable, virtual methods (speak, changemsg, ghostinfo, destructor), and class-specific fields (some raw char* pointers, some std::string).

## Concept

A C++ ghost management program (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. Source code (ghostparty.cpp) is provided. The player manages a vector ghostlist of polymorphic ghost objects — 10 ghost subclasses (Werewolf, Devil, Zombie, Skull, Mummy, Dullahan, Vampire, Yuki-onna, Kasa-obake, Alan). Each has a vtable, virtual methods (speak, changemsg, ghostinfo, destructor), and class-specific fields (some raw char* pointers, some std::string).

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A C++ ghost management program (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. Source code (ghostparty.cpp) is provided. The player manages a vector ghostlist
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A C++ ghost management program (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. Source code (ghostparty.cpp) is provided. The player manages a vector ghostlist of polymorphic ghost objects — 10 ghost subclasses (Werewolf, Devil, Zombie, Skull, Mummy, Dullahan, Vampire, Yuki-onna, Kasa-obake, Alan). Each has a vtable, virtual methods (speak, changemsg, ghostinfo, destructor), and class-specific fields (some raw char* pointers, some std::string).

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
- Path: `ctf-pwn/pwnable-tw/ghost_party.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/ghost_party.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/ghost_party.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
