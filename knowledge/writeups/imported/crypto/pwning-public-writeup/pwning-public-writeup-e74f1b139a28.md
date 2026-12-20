# GateCodeGate (rev, 901 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57B054F11689D926`
> Repository: pwning/public-writeup
> Original path: codegate2023/GateCodeGate/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/GateCodeGate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Codegate 2023
**Difficulty:** 

## Description

We're given a stripped x86-64 ELF executable. It accepts a string at stdin, and then prints "wrong". Presumably, our job is to pass a valid string that will be accepted.

## Concept

We're given a stripped x86-64 ELF executable. It accepts a string at stdin, and then prints "wrong". Presumably, our job is to pass a valid string that will be accepted.

## Objective

Reproduce the documented solution for GateCodeGate (rev, 901 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, z3

## Phases

### exploitation: Solution

@5w1Min recognized that the whole binary is just a massive main function which calls out to a collection of operations (and/or/not/shl/...), but that there is no real control flow at play; it is purely a huge computation. All the operations were happening on 32-bit values, and likely this could be solved by some form of symbolic execution. After annotating a little bit, she handed me (@f0xtr0t) an assembly dump, while working trying to see if angr might work on this challenge. I wrote up a short

Documented artifact:
After ~30 minutes of execution time, and 30+ GiB of RAM in constant use, it
still hadn't finished.

@ubuntor took the script, and switched out z3 to CVC5 ([full script](./solv_cvc5.py)):

**Expected:** This completed in ~5 minutes, and used ~4 GiB of memory to do so.

Flage!

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2023/GateCodeGate/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/GateCodeGate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
