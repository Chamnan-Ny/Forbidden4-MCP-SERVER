# baby-kpwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4C851FE550ED7A6`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/WRECKCTF/2026/pwn/baby_kpwn/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/WRECKCTF/2026/pwn/baby_kpwn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

AmIAHuman baby's first kernel pwn. xv6-riscv with shared memory that doesn't quite work right. send a base64-encoded RISC-V ELF on a single line. xv6 boots and runs it.

## Concept

AmIAHuman baby's first kernel pwn. xv6-riscv with shared memory that doesn't quite work right. send a base64-encoded RISC-V ELF on a single line. xv6 boots and runs it.

## Objective

Reproduce the documented solution for baby-kpwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Building a binary
- Building a binary (command 2)

## Tools

pwntools, git

## Phases

### analysis: Building a binary

Write your program as user/exploit.c, add $U/_exploit to UPROGS in the Makefile, then build: Your binary is at user/_exploit.

```bash
git clone https://github.com/mit-pdos/xv6-riscv.git
cd xv6-riscv
git checkout 5474d4bf72fd95a6e5c735c2d7f208f58990ceab
git apply ../patch.diff
```

### analysis: Building a binary (command 2)

Write your program as user/exploit.c, add $U/_exploit to UPROGS in the Makefile, then build: Your binary is at user/_exploit.

```bash
make CPUS=2 TOOLPREFIX=riscv64-linux-gnu-
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/WRECKCTF/2026/pwn/baby_kpwn/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/WRECKCTF/2026/pwn/baby_kpwn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
