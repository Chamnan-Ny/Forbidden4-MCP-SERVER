# CTF Misc - Games, VMs & Constraint Solving (Part 3) - SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E856E44376ED747`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#seccomp-bypass-via-high-bit-file-descriptor-trick-33c3-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(tea): SECCOMP filter blocks close(fd) for fd values 0, 1, and 2 (stdin/stdout/stderr). Bypass: close(0x8000000000000002) passes the 64-bit comparison (not equal to 2) but the kernel truncates the fd argument to 32 bits, actually closing fd 2. This frees fd 2, so the next open() returns fd 2. Now write(2, ...) writes to the newly opened file instead of stderr, and SECCOMP allows it because fd 2 was never explicitly blocked for write.

## Concept

Apply the documented SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (tea): SECCOMP filter blocks close(fd) for fd values 0, 1, and 2 (stdin/stdout/stderr). Bypass: close(0x8000000000000002) passes the 64-bit comparison (not equal to 2) but the kern
- SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016)

## Tools

file

## Phases

### analysis: Recognize SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016)

(tea): SECCOMP filter blocks close(fd) for fd values 0, 1, and 2 (stdin/stdout/stderr). Bypass: close(0x8000000000000002) passes the 64-bit comparison (not equal to 2) but the kernel truncates the fd argument to 32 bits, actually closing fd 2. This frees fd 2, so the next open() returns fd 2. Now write(2, ...) writes to the newly opened file instead of stderr, and SECCOMP allows it because fd 2 was never explicitly blocked for write.

### exploitation: SECCOMP Bypass via High-Bit File Descriptor Trick (33C3 CTF 2016)

Apply the documented seccomp bypass via high-bit file descriptor trick (33c3 ctf 2016) technique with challenge-specific parameters and inspect the result.

```c
// SECCOMP rule: deny close(fd) where fd == 0 || fd == 1 || fd == 2
// Bypass: close with high-bit set
close(0x8000000000000002);  // SECCOMP sees fd != 2 (64-bit compare) -> ALLOW
// Kernel: fd = (int)(0x8000000000000002) = 2 -> closes fd 2

open("/proc/self/mem", O_WRONLY);  // returns fd 2 (lowest available)
// Now write to /proc/self/mem via fd 2 to modify parent process memory
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#seccomp-bypass-via-high-bit-file-descriptor-trick-33c3-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
