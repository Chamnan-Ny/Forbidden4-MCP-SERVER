# auth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5171183A0BDB8082`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: pwn/auth/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/pwn/auth/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "You can't break my authentification system, the password is never read! nc HOST PORT" The file auth was provided.

## Concept

Description: "You can't break my authentification system, the password is never read! nc HOST PORT" The file auth was provided.

## Objective

Reproduce the documented solution for auth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

netcat, checksec, file, ghidra

## Phases

### analysis: Writeup

The first step in all binary exploitation challenges related to ELF files is: file, checksec and ghidra. It's a 64-bit LSB ELF, dynamically linked and not striped with only NX enabled. Ghidra recovers the content of the main function and highlights a vulnerability: a stack-based buffer overflow in local_a8[64] caused by fgets(local_a8, 100, stdin). The goal is to reach the admin function that prints the flag. This requires local_a8 to be equal to "admin" and local_68 to be equal to "ꓷꓤOMSSⱯꓒ". S

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `pwn/auth/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/pwn/auth/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
