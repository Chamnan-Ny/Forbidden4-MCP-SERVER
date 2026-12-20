# calc — pwnable.tw (150 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-440FA09CB0997538`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/calc.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/calc.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A statically linked, 32-bit calculator binary that evaluates arithmetic expressions. The user enters expressions like 1+2*3, and the program prints the result. It supports +, -, *, /, and %. Input is read line-by-line; an empty line exits the calculator.

## Concept

A statically linked, 32-bit calculator binary that evaluates arithmetic expressions. The user enters expressions like 1+2*3, and the program prints the result. It supports +, -, *, /, and %. Input is read line-by-line; an empty line exits the calculator.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A statically linked, 32-bit calculator binary that evaluates arithmetic expressions. The user enters expressions like 1+2*3, and the program prints the result. It supports +, -, *,
- Challenge Overview

## Tools

checksec

## Phases

### analysis: Recognize Challenge Overview

A statically linked, 32-bit calculator binary that evaluates arithmetic expressions. The user enters expressions like 1+2*3, and the program prints the result. It supports +, -, *, /, and %. Input is read line-by-line; an empty line exits the calculator.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     i386-32-little
  RELRO:    Partial RELRO
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE               # fixed base 0x08048000
  Linking:  Statically linked     # no libc.so — all gadgets in binary
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/calc.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/calc.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/calc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
