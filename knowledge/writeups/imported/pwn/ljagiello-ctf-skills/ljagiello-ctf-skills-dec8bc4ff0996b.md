# Printable — pwnable.tw (400 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-269C09DA6047393F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/printable.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/printable.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A minimal x86-64 No-PIE binary with Full RELRO, NX, and no stack canary check. The program reads 0x80 bytes, then printfs the buffer as a format string — but close(1) is called *before* the format string executes, making the output blind. After printf, exit(0) is called — the main function never returns.

## Concept

A minimal x86-64 No-PIE binary with Full RELRO, NX, and no stack canary check. The program reads 0x80 bytes, then printfs the buffer as a format string — but close(1) is called *before* the format string executes, making the output blind. After printf, exit(0) is called — the main function never returns.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A minimal x86-64 No-PIE binary with Full RELRO, NX, and no stack canary check. The program reads 0x80 bytes, then printfs the buffer as a format string — but close(1) is called *be
- Challenge Overview

## Tools

checksec, file

## Phases

### analysis: Recognize Challenge Overview

A minimal x86-64 No-PIE binary with Full RELRO, NX, and no stack canary check. The program reads 0x80 bytes, then printfs the buffer as a format string — but close(1) is called *before* the format string executes, making the output blind. After printf, exit(0) is called — the main function never returns.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO          # GOT is read-only
  Stack:    No canary found     # canary exists but exit() is called, never checked
  NX:       NX enabled
  PIE:      No PIE (0x400000)
  libc:     glibc 2.23 (Ubuntu GLIBC 2.23-0ubuntu5)
```

### analysis: Challenge Overview (implementation 2)

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```c
void main() {
    char buf[0x80];             // rbp-0x90
    init_proc();                // setvbuf(stdin/out/err, ...); alarm(60)
    memset(buf, 0, 0x80);
    printf("Input :");          // flushed to fd1 BEFORE close
    close(1);                   // stdout closed — printf output goes nowhere
    read(0, buf, 0x80);         // 0x80 bytes, no overflow
    printf(buf);                // FORMAT STRING BUG (blind — fd1 is closed)
    exit(0);                    // never returns through main
}
```

### analysis: Challenge Overview (implementation 3)

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

**Expected:** 0x601020 : FILE *stdout   → &_IO_2_1_stdout_
0x601030 : FILE *stdin    → &_IO_2_1_stdin_
0x601040 : FILE *stderr   → &_IO_2_1_stderr_

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/printable.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/printable.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/printable.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
