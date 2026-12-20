# coregasm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29B65689F2C0D635`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/plaid-ctf-2022/coregasm/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/coregasm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2022
**Difficulty:** 

## Description

To read otp, we search for the _IO_FILE object that was opened for the otp file (by searching for 0xfbad file header), and then read the buffer associated with it.

## Concept

To read otp, we search for the _IO_FILE object that was opened for the otp file (by searching for 0xfbad file header), and then read the buffer associated with it.

## Objective

Reproduce the documented solution for coregasm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag 4

## Tools

strings, file

## Phases

### flag_recovery: Flag 4

This was solved by referencing ST registers:

Documented artifact:
st0            15.6579354707501636756 (raw 0x4002fa86e7581c014d00)
st1            214.831820219884093451 (raw 0x4006d6d4f22b808dbff5)
st2            2526.22752352315034186 (raw 0x400a9de3a3efb4b005ce)
st3            24751.5189151917131252 (raw 0x400dc15f09af40839c63)
st4            193984.053677134516846 (raw 0x4010bd70036f723852be)
st5            1139716.96293101242827 (raw 0x40138b2027b4152cb578)
st6            4457828.61824004405162 (raw 0x4015880ac93c89f5848f)
st7            8758372.44193981720582 (raw 0x401685a4647122f7c5b3)

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/plaid-ctf-2022/coregasm/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/coregasm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
