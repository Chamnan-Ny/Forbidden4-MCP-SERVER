# No Open Door

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCA8704671B425D4`
> Repository: AymenBoukadida/wolvctf-2026-pwn
> Original path: 07-no-open-door/README.md
> Source: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/07-no-open-door/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Wolvctf 2026 Pwn
**Difficulty:** 

## Description

main() reads 0x200 bytes into a 64-byte stack buffer, so the saved return address can be overwritten. The seccomp filter allows syscall 437. On x86-64 that is openat2, not openat. This is the missed syscall.

## Concept

main() reads 0x200 bytes into a 64-byte stack buffer, so the saved return address can be overwritten. The seccomp filter allows syscall 437. On x86-64 that is openat2, not openat. This is the missed syscall.

## Objective

Reproduce the documented solution for No Open Door and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat, file

## Phases

### exploitation: Exploit

Build a ROP chain that reads /flag and an open_how structure into bss. Call openat2(AT_FDCWD, "/flag", &how, 24). Move the returned fd into rdi with xchg rdi, rax, then use read and write to print the file. Use the clean syscall; ret at 0x414b36. The one at 0x401ee4 issues an extra syscall.

**Expected:** returned fd into rdi with xchg rdi, rax, then use read and write to print the file.

## Source

- Repository: `AymenBoukadida/wolvctf-2026-pwn`
- Path: `07-no-open-door/README.md`
- Commit: `2de6d96e78af4891940332612d4f21b1dd64ed49`
- URL: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/07-no-open-door/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
