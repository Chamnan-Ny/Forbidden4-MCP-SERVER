# pwn160 redos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C4C1B466EA7A24E`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/pwn160-redos/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn160-redos/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Here are some files to help you along. Find the flag from /ctf/level2.server There is a sample client in /ctf/level2.client (you may need to write your own) It is running on os-uedhyevi.9447.plumbing port 9447

## Concept

Here are some files to help you along. Find the flag from /ctf/level2.server There is a sample client in /ctf/level2.client (you may need to write your own) It is running on os-uedhyevi.9447.plumbing port 9447

## Objective

Reproduce the documented solution for pwn160 redos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing

## Phases

### analysis: Reversing

Now, we are given the full setup for running the challenge, which reveals that this is a custom kernel running under qemu. Reversing the kernel, we see that there is a ctf_drm syscall (number 0x15) that allows a flag to be read from the kernel (and then clears the flag from kernel memory so that it can only be used once). The kernel runs an init program which starts ctf/level3 --silent ctf/level2.server --silent then finally ctf/level1 the calculator program that gave us in calcpop reloaded. Rev

Documented artifact:
struct command {
  uint32_t cmd;
  uint32_t ready;  // when this is 1, the server handles the command.
  char key[8];
  char value[8];
};

**Expected:** reveals that this is a custom kernel running under qemu.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/pwn160-redos/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn160-redos/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
