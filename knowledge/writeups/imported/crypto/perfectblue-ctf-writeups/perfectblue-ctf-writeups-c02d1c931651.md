# Uncle Sam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-708CCDA571656239`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/asis-ctf-2018-quals/uncle-sam/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/uncle-sam/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Uncle Sam.

## Concept

Reproduce the documented solution for Uncle Sam and recover the flag.

## Objective

Reproduce the documented solution for Uncle Sam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Uncle Sam needs your help!
n = pubkey

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
x = (p+q-1)^-1 (mod phi)
c_q = enc^x (mod q)
real_d = p^-1 (mod q-1)
m = c_q^real_d (mod q)

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/asis-ctf-2018-quals/uncle-sam/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/uncle-sam/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
