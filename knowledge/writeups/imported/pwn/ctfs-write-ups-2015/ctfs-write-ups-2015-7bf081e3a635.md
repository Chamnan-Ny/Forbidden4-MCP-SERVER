# Hackcon 2015: Did you mean

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C2EFE10E0343089`
> Repository: ctfs/write-ups-2015
> Original path: hackcon-2015/pwnage/DidYouMean/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackcon-2015/pwnage/DidYouMean/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Hackcon 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for Hackcon 2015: Did you mean and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, file, ltrace

## Phases

### analysis: Meta

Keywords: Format String fs Difficulty: beginner We are given a x86-64bit non-stripped ELF for Linux: Running it: ltrace -f: Looks like we have to provide a flag file named flag.txt with a flag in it: echo '<REDACTED_FLAG>' > flag.txt Running it again: It echos back whatever we are saying! Trying a Stack Buffer Overflow: Looks like we can't smash the stack and only provide up to 99/100 bytes of input. We try to verify this again with ltrace -f: We see a fopen on our flag file and a fgets th

```bash
file pwnie
pwnie: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=b87bef02278df740b6c0011e989f39b08ccfc998, not stripped
```

**Expected:** We see a fopen on our flag file and a fgets that reads the flag into the stack at 0x7fff475ce060.

### analysis: Meta (command 2)

Keywords: Format String fs Difficulty: beginner We are given a x86-64bit non-stripped ELF for Linux: Running it: ltrace -f: Looks like we have to provide a flag file named flag.txt with a flag in it: echo '<REDACTED_FLAG>' > flag.txt Running it again: It echos back whatever we are saying! Trying a Stack Buffer Overflow: Looks like we can't smash the stack and only provide up to 99/100 bytes of input. We try to verify this again with ltrace -f: We see a fopen on our flag file and a fgets th

```bash
./pwnie
No!
```

**Expected:** We see a fopen on our flag file and a fgets that reads the flag into the stack at 0x7fff475ce060.

### analysis: Meta (command 3)

Keywords: Format String fs Difficulty: beginner We are given a x86-64bit non-stripped ELF for Linux: Running it: ltrace -f: Looks like we have to provide a flag file named flag.txt with a flag in it: echo '<REDACTED_FLAG>' > flag.txt Running it again: It echos back whatever we are saying! Trying a Stack Buffer Overflow: Looks like we can't smash the stack and only provide up to 99/100 bytes of input. We try to verify this again with ltrace -f: We see a fopen on our flag file and a fgets th

```bash
ltrace -f ./pwnie
[pid 3161] __libc_start_main(0x4006c0, 1, 0x7fff95c96be8, 0x4008b0 
[pid 3161] fopen("flag.txt", "r")                     = 0
[pid 3161] puts("No!"No!
)                                = 4
[pid 3161] fflush(0x7f5b83ac7400)                     = 0
[pid 3161] +++ exited (status 255) +++
```

**Expected:** We see a fopen on our flag file and a fgets that reads the flag into the stack at 0x7fff475ce060.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hackcon-2015/pwnage/DidYouMean/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackcon-2015/pwnage/DidYouMean/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
