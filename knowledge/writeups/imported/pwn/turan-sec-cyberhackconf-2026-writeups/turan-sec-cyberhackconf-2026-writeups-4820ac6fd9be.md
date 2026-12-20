# kpwn me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4090DEAC7DEE971C`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: pwn/kpwn-me/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/kpwn-me/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A kernel pwn challenge. Player files: bzImage, initramfs.cpio.gz, run.sh

## Concept

A kernel pwn challenge. Player files: bzImage, initramfs.cpio.gz, run.sh

## Objective

Reproduce the documented solution for kpwn me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gdb

## Phases

### exploitation: Solution

simple race condition in the kernel abusing from userfaultd Attack vector: Race condition in the kernel module abusing userfaultfd. Steps: 1. Reverse engineer the kernel module from the provided initramfs.cpio.gz 2. Identify the race condition vulnerability 3. Use userfaultfd to win the race and escalate privileges 4. Read the flag from /root/flag.txt or similar Tools: qemu, pwndbg, userfaultfd, kernel exploit primitives

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `pwn/kpwn-me/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/kpwn-me/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
