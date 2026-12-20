# Bash Revenge — pwnable.tw (500 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F2CCC6132A4A859`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/bash_revenge.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash_revenge.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

You connect to a chroot-jailed bash 4.3.0(2) shell on x86-64. The jail contains only bash and its libraries — no cat, ls, id, or any other binary. The flag is at /flag, root-owned and outside the chroot. A separate root xinetd service on 127.0.0.1:1337 serves the flag via /bin/cat /flag. Bash is built without /dev/tcp support, so the only way to get the flag is to gain arbitrary code execution inside bash and use raw socket()/connect() syscalls to reach the loopback flag service.

## Concept

You connect to a chroot-jailed bash 4.3.0(2) shell on x86-64. The jail contains only bash and its libraries — no cat, ls, id, or any other binary. The flag is at /flag, root-owned and outside the chroot. A separate root xinetd service on 127.0.0.1:1337 serves the flag via /bin/cat /flag. Bash is built without /dev/tcp support, so the only way to get the flag is to gain arbitrary code execution inside bash and use raw socket()/connect() syscalls to reach the loopback flag service.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- You connect to a chroot-jailed bash 4.3.0(2) shell on x86-64. The jail contains only bash and its libraries — no cat, ls, id, or any other binary. The flag is at /flag, root-owned
- Challenge Overview

## Phases

### analysis: Recognize Challenge Overview

You connect to a chroot-jailed bash 4.3.0(2) shell on x86-64. The jail contains only bash and its libraries — no cat, ls, id, or any other binary. The flag is at /flag, root-owned and outside the chroot. A separate root xinetd service on 127.0.0.1:1337 serves the flag via /bin/cat /flag. Bash is built without /dev/tcp support, so the only way to get the flag is to gain arbitrary code execution inside bash and use raw socket()/connect() syscalls to reach the loopback flag service.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

**Expected:** bin/bash:
  Arch:     amd64-64-little
  RELRO:    Partial RELRO        # GOT writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE (0x400000)    # Fixed addresses in .text/.bss/.got
  NOT stripped
  Uses bash's OWN internal allocator (lib/malloc/malloc.c), NOT glibc malloc

libc: Ubuntu 16.04 glibc 2.23-0ubuntu10

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/bash_revenge.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash_revenge.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash_revenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
