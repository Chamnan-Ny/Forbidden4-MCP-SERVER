# Hardened Redis&emsp;Clone-and-Pwn, 276 points

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-512DDEE57AB4DE52`
> Repository: pwning/public-writeup
> Original path: rwctf2023/pwn_hardenedredis/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/pwn_hardenedredis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

Public rwctf 2023 write-up for Hardened Redis&emsp;Clone-and-Pwn, 276 points.

## Concept

Public rwctf 2023 write-up for Hardened Redis&emsp;Clone-and-Pwn, 276 points.

## Objective

Reproduce the documented solution for Hardened Redis&emsp;Clone-and-Pwn, 276 points and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gdb, strings, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
rename-command MODULE ""
rename-command CONFIG ""
rename-command SCRIPT ""
rename-command SAVE ""

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
MALLCTL  []
    Get or set a malloc tuning integer.
MALLCTL-STR  []
    Get or set a malloc tuning string.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
127.0.0.1:6379> DEBUG MALLCTL arena.0.extent_hooks
(integer) 140527789771264

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 7fcf2cfd7000-7fcf2cfdc000 r--p 000b0000 00:36 19270196                   /usr/lib/x86_64-linux-gnu/libjemalloc.so.2

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
127.0.0.1:6379> DEBUG MALLCTL-STR arena.0.dss
"secondary"
127.0.0.1:6379> DEBUG MALLCTL-STR thread.prof.name
""

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
127.0.0.1:6379> DEBUG MALLCTL thread.prof.name 140527789721616
(error) ERR Bad address

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/pwn_hardenedredis/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/pwn_hardenedredis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
