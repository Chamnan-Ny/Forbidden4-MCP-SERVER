# ASIS Quals CTF 2015: KeyLead

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A809676CEE1681B`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/reverse/keylead/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/reverse/keylead/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym Keywords: x86-64 Linux Executable, stripped Patching We are given a xz-compressed 64-bit Linux Executable for x86: Running the binary yields a dice rolling game: Looks like we have to win the game to get the flag by rolling the combination 3,1,3,3,7 - so we find for the branch that is followed on success. We open the executable with radare2 and disassemble the main function to see a cascade of cmp checks and several calls of time on success as well as the possible final states we can be in: The function sub.putchar_6b6, which prints the flag on success, is pretty massive. Reversing such a complex function would be a waste of time. Thus, we patch the conditional jumps (as seen in add

## Concept

by polym Keywords: x86-64 Linux Executable, stripped Patching We are given a xz-compressed 64-bit Linux Executable for x86: Running the binary yields a dice rolling game: Looks like we have to win the game to get the flag by rolling the combination 3,1,3,3,7 - so we find for the branch that is followed on success. We open the executable with radare2 and disassemble the main function to see a cascade of cmp checks and several calls of time on success as well as the possible final states we can be in: The function sub.putchar_6b6, which prints the flag on success, is pretty massive. Reversing such a complex function would be a waste of time. Thus, we patch the conditional jumps (as seen in add

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: KeyLead and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, radare2

## Phases

### analysis: Write-up

by polym Keywords: x86-64 Linux Executable, stripped Patching We are given a xz-compressed 64-bit Linux Executable for x86: Running the binary yields a dice rolling game: Looks like we have to win the game to get the flag by rolling the combination 3,1,3,3,7 - so we find for the branch that is followed on success. We open the executable with radare2 and disassemble the main function to see a cascade of cmp checks and several calls of time on success as well as the possible final states we can be

```bash
unxz  key
file key
key: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=c1d5a4a7ffa57a2335f88093530dc89c1c71ec72, stripped
```

### analysis: Write-up (command 2)

by polym Keywords: x86-64 Linux Executable, stripped Patching We are given a xz-compressed 64-bit Linux Executable for x86: Running the binary yields a dice rolling game: Looks like we have to win the game to get the flag by rolling the combination 3,1,3,3,7 - so we find for the branch that is followed on success. We open the executable with radare2 and disassemble the main function to see a cascade of cmp checks and several calls of time on success as well as the possible final states we can be

```bash
./key
hi all ----------------------
Welcome to dice game!
You have to roll 5 dices and get 3, 1, 3, 3, 7 in order.
Press enter to roll.

You rolled 1, 1, 4, 2, 5.
You DID NOT roll as I said!
Bye bye~
```

### analysis: Write-up (command 3)

by polym Keywords: x86-64 Linux Executable, stripped Patching We are given a xz-compressed 64-bit Linux Executable for x86: Running the binary yields a dice rolling game: Looks like we have to win the game to get the flag by rolling the combination 3,1,3,3,7 - so we find for the branch that is followed on success. We open the executable with radare2 and disassemble the main function to see a cascade of cmp checks and several calls of time on success as well as the possible final states we can be

```bash
./key-patched
hi all ----------------------
Welcome to dice game!
You have to roll 5 dices and get 3, 1, 3, 3, 7 in order.
Press enter to roll.

You rolled 1, 2, 5, 1, 4.
You rolled as I said! I'll give you the flag.
<REDACTED_FLAG>$
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/reverse/keylead/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/reverse/keylead/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
