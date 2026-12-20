# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E49FEE01E45E61FF`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Safe/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Safe/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Imported HTML.

## Concept

Public ctf 11 write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, gdb, file, john, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
# Exploit 
I plan to write the string /bin/sh into .data and then call system() .

Now I just need to find some addresses, and I have an exploit.
In `gdb`, I’ll disassemble main:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Also, we can use `ropper` as `POP RDI gadget`

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
The gadget at `0x40120b` looks perfect.

Then we can write the exploited script here:
Phase 1: Leak the real address of `puts@GLIBC` to calculate the base address of `libc`.

Phase 2: Calculate the address of the /bin/sh string, construct the `ROP` chain of `system("/bin/sh")`, and execute the shell.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Then we can get the shell as `user`

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** There was nothing on this box. No python, no `python3`, no `nc`. But ssh was listening, so I put my public key in the authorized_keys file, then connected via ssh and got a full shell:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Then we can use `ssh` to connect it

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Safe/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Safe/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
