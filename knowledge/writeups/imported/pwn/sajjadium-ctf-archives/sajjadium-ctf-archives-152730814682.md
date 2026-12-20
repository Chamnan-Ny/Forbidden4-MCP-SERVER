# kone gadget

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B8D97F7F73B2CDC`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/SECCON/2021/pwn/kone_gadget/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/SECCON/2021/pwn/kone_gadget/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Public ctfs write-up for kone gadget.

## Concept

Reproduce the documented solution for kone gadget and recover the flag.

## Objective

Reproduce the documented solution for kone gadget and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 1337 64 seccon sys_seccon

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
SYSCALL_DEFINE1(seccon, unsigned long, rip)
{
  asm volatile("xor %%edx, %%edx;"
               "xor %%ebx, %%ebx;"
               "xor %%ecx, %%ecx;"
               "xor %%edi, %%edi;"
               "xor %%esi, %%esi;"
               "xor %%r8d, %%r8d;"
               "xor %%r9d, %%r9d;"
               "xor %%r10d, %%r10d;"
               "xor %%r11d, %%r11d;"
               "xor %%r12d, %%r12d;"
               "xor %%r13d, %%r13d;"
               "xor %%r14d, %%r14d;"
               "xor %%r15d, %%r15d;"
               "xor %%ebp, %%ebp;"
               "xor %%esp, %%esp;"
               "jmp %0;"
               "ud2;"
               : : "rax"(rip));
  return 0;
}
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/SECCON/2021/pwn/kone_gadget/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/SECCON/2021/pwn/kone_gadget/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
