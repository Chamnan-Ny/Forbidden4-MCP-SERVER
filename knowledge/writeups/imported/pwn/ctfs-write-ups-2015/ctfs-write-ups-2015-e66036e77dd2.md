# 9447 CTF 2015: calcpop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA3A1891B4EBB8CB`
> Repository: ctfs/write-ups-2015
> Original path: 9447-ctf-2015/exploitation/calcpop/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/exploitation/calcpop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

by f0rki We can connect to the challenge and send it two numbers, which it will add for us. If we send something without a space, it will tell us the address of our input, because instead of %s there is a %p in the format string: forward stack based buffer overflow: overwrite the return address with the address we got from the infoleak. This is pretty straightforward using a pwntools script. Here is the exploit. <REDACTED_FLAG>

## Concept

by f0rki We can connect to the challenge and send it two numbers, which it will add for us. If we send something without a space, it will tell us the address of our input, because instead of %s there is a %p in the format string: forward stack based buffer overflow: overwrite the return address with the address we got from the infoleak. This is pretty straightforward using a pwntools script. Here is the exploit. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 9447 CTF 2015: calcpop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python, pwntools, checksec, file

## Phases

### analysis: Write-up

by f0rki We can connect to the challenge and send it two numbers, which it will add for us. If we send something without a space, it will tell us the address of our input, because instead of %s there is a %p in the format string: forward stack based buffer overflow: overwrite the return address with the address we got from the infoleak. This is pretty straightforward using a pwntools script. Here is the exploit. <REDACTED_FLAG>

```bash
python -c 'import sys; sys.stdout.write("A"*256)' | nc calcpop-4gh07blg.9447.plumbing 9447
Welcome to calc.exe
Missing a space; your input was 0xff8b44d0
Missing a space; your input was 0xff8b44d0
timeout: the monitored command dumped core
/usr/local/bin/ctf_wrapper.sh: line 6: 13607 Segmentation fault      timeout 300 $1 $2
```

**Expected:** Missing a space; your input was %p\n

### analysis: Write-up (command 2)

by f0rki We can connect to the challenge and send it two numbers, which it will add for us. If we send something without a space, it will tell us the address of our input, because instead of %s there is a %p in the format string: forward stack based buffer overflow: overwrite the return address with the address we got from the infoleak. This is pretty straightforward using a pwntools script. Here is the exploit. <REDACTED_FLAG>

```bash
checksec --file calcpop
RELRO           STACK CANARY      NX            PIE             RPATH      RUNPATH      FILE
Partial RELRO   No canary found   NX disabled   No PIE          No RPATH   No RUNPATH   calcpop
```

**Expected:** Missing a space; your input was %p\n

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `9447-ctf-2015/exploitation/calcpop/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/exploitation/calcpop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
