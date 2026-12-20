# Wall Rose

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0DE01D4746373A9`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/HITCON/2023/Quals/pwn/Full_Chain_Wall_Rose/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/HITCON/2023/Quals/pwn/Full_Chain_Wall_Rose/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Ctfs
**Difficulty:** 

## Description

Wall Rose Challenge nc {target_ip} 30001 Instruction You have a busybox shell running as user user /home/user/rose.ko is a vulnerable kernel driver Try exploiting /home/user/rose.ko to achieve privilege escalation You may assumed that Busybox, the Linux kernel, and Qemu are not vulnerable. Files ./share/rose.ko: The vulnerable driver ./src/rose.c: The source code of rose.c Flag location /home/user/flag Notes FG-KASLR is enabled Your exploit should be kernel-agnostic. In other words, it should not rely on any kernel offsets

## Concept

Wall Rose Challenge nc {target_ip} 30001 Instruction You have a busybox shell running as user user /home/user/rose.ko is a vulnerable kernel driver Try exploiting /home/user/rose.ko to achieve privilege escalation You may assumed that Busybox, the Linux kernel, and Qemu are not vulnerable. Files ./share/rose.ko: The vulnerable driver ./src/rose.c: The source code of rose.c Flag location /home/user/flag Notes FG-KASLR is enabled Your exploit should be kernel-agnostic. In other words, it should not rely on any kernel offsets

## Objective

Reproduce the documented solution for Wall Rose and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
/home/user/flag
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/HITCON/2023/Quals/pwn/Full_Chain_Wall_Rose/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/HITCON/2023/Quals/pwn/Full_Chain_Wall_Rose/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
