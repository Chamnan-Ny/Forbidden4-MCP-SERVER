# steg100 binned

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E64E0107867290F`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/steg100-binned/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg100-binned/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

We noticed this binary running in prod. Can you find out what it is hiding?

## Concept

We noticed this binary running in prod. Can you find out what it is hiding?

## Objective

Reproduce the documented solution for steg100 binned and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, strace

## Phases

### exploitation: Solution

Disassembling this program shows that it makes a ton of weird system calls, such as getpeername on an unconnected socket, sysinfo, syslog, and capget. We use strace to dump out the full list of syscalls that it calls: write(1, "Begin working out flag...\n", 26) = 26 fork() = 14458 getpeername(3, 0x7ffdfa5ad500, [16]) = -1 ENOTCONN (Transport endpoint is not connected) getpeername(3, 0x7ffdfa5ad500, [16]) = -1 ENOTCONN (Transport endpoint is not connected) getsockopt(3, SOL_SOCKET, SO_ERROR, [0],

**Expected:** shows that it makes a ton of weird system calls, such as getpeername on an unconnected socket, sysinfo, syslog, and capget.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/steg100-binned/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg100-binned/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
