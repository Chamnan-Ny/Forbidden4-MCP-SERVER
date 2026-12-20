# Kidding — pwnable.tw (300 pts) - Getting the Flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DC5E00587D6968E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/kidding.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/kidding.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A statically linked i386 binary with a trivial stack buffer overflow — but with a cruel twist: main() calls close(0); close(1); close(2) before returning, destroying all standard I/O file descriptors. After hijacking the return address, there is no stdin/stdout/stderr and no second read — everything must fit in the initial read(0, buf, 0x64) of 100 bytes.

## Concept

A statically linked i386 binary with a trivial stack buffer overflow — but with a cruel twist: main() calls close(0); close(1); close(2) before returning, destroying all standard I/O file descriptors. After hijacking the return address, there is no stdin/stdout/stderr and no second read — everything must fit in the initial read(0, buf, 0x64) of 100 bytes.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A statically linked i386 binary with a trivial stack buffer overflow — but with a cruel twist: main() calls close(0); close(1); close(2) before returning, destroying all standard I
- Challenge Overview
- The flag file /home/flag/I_am_fl4g is not world-readable. A setuid helper /home/flag/get_flag reads a path from stdin, compares it to "./I_am_fl4g", and prints the flag:
- Getting the Flag

## Tools

checksec, file

## Phases

### analysis: Recognize Getting the Flag

The flag file /home/flag/I_am_fl4g is not world-readable. A setuid helper /home/flag/get_flag reads a path from stdin, compares it to "./I_am_fl4g", and prints the flag:

### exploitation: Getting the Flag

Apply the documented getting the flag technique with challenge-specific parameters and inspect the result.

```bash
cd /home/flag && echo ./I_am_fl4g | ./get_flag
# → "Here is your flag: <REDACTED_FLAG>"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/kidding.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/kidding.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/kidding.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/kidding.md#getting-the-flag

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
