# engineOnline

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-790F011648F93D36`
> Repository: pwning/public-writeup
> Original path: 0ctf2017/engineOnline/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/engineOnline/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 CTF 2017
**Difficulty:** 

## Description

engineOnline was a remote pwnable with a provided glibc. The binary implements a kind of model-finder for a user-supplied system of boolean logical equations. As part of this, it ends up executing instructions like a VM. See the writeup for engineTest for more detail on this; both challenges used the same binary. The rough logic of the program is as follows: 1. Read a user-supplied number variable_count. A global heap buffer bit_buf of this many bits is allocated. 2. Read a user-supplied list of equations into a heap buffer prog_buf. Each equation is a 5-qword long 'instruction', made up of an opcode and several indices into bit_buf as operands. 3. Perform a kind of topo-sort on the equation

## Concept

engineOnline was a remote pwnable with a provided glibc. The binary implements a kind of model-finder for a user-supplied system of boolean logical equations. As part of this, it ends up executing instructions like a VM. See the writeup for engineTest for more detail on this; both challenges used the same binary. The rough logic of the program is as follows: 1. Read a user-supplied number variable_count. A global heap buffer bit_buf of this many bits is allocated. 2. Read a user-supplied list of equations into a heap buffer prog_buf. Each equation is a 5-qword long 'instruction', made up of an opcode and several indices into bit_buf as operands. 3. Perform a kind of topo-sort on the equation

## Objective

Reproduce the documented solution for engineOnline and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The primary bug in the engineOnline binary is the one indicated in step 4 above: a one-shot out-of-bounds write that allows you to overwrite data after the end of a heap buffer. You have bit-level precision with your writes (i.e. you don't need to clobber anything), but ASLR is on so you (apparently) may only target other data on the heap. Because your input write indices are 64-bit values representing bit-indices, you only have 56-bits of range and therefore essentially can only write after the

## Source

- Repository: `pwning/public-writeup`
- Path: `0ctf2017/engineOnline/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/engineOnline/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
