# re300 mixerbox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-790D1BD7FBA5FC52`
> Repository: pwning/public-writeup
> Original path: hitcon2016/re300-mixerbox/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/re300-mixerbox/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

As the description states, the goal is to reverse engineer a Linux binary that uses both 32-bit and 64-bit code. We used gdb and IDA Pro to statically analyze the binary and then confirm our hypotheses by running the program. The program implements some basic cryptographic primitives: swap columns, swap rows, swap blocks, rotate, mix, etc. We spent most of our time reimplementing the algorithm in python. Once our python implementation was correct, we inversed every operation. With the inverse algorithm, we were able to extract the secret. Solution: exploit.py

## Concept

As the description states, the goal is to reverse engineer a Linux binary that uses both 32-bit and 64-bit code. We used gdb and IDA Pro to statically analyze the binary and then confirm our hypotheses by running the program. The program implements some basic cryptographic primitives: swap columns, swap rows, swap blocks, rotate, mix, etc. We spent most of our time reimplementing the algorithm in python. Once our python implementation was correct, we inversed every operation. With the inverse algorithm, we were able to extract the secret. Solution: exploit.py

## Objective

Reproduce the documented solution for re300 mixerbox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, gdb, ida

## Phases

### analysis: Writeup

As the description states, the goal is to reverse engineer a Linux binary that uses both 32-bit and 64-bit code. We used gdb and IDA Pro to statically analyze the binary and then confirm our hypotheses by running the program. The program implements some basic cryptographic primitives: swap columns, swap rows, swap blocks, rotate, mix, etc. We spent most of our time reimplementing the algorithm in python. Once our python implementation was correct, we inversed every operation. With the inverse al

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/re300-mixerbox/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/re300-mixerbox/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
