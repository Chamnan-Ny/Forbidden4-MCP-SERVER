# ReadableKernelModule — Pwnable/Misc Problem — Writeup by Corwin de Boor (@strikeskids)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43F5538D878F5BD3`
> Repository: pwning/public-writeup
> Original path: twctf2018/rkm/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/rkm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

This problem takes the StringIPC vulnerable kernel module from CSAW Finals 2015 and removes the write primitive.

## Concept

This problem takes the StringIPC vulnerable kernel module from CSAW Finals 2015 and removes the write primitive.

## Objective

Reproduce the documented solution for ReadableKernelModule — Pwnable/Misc Problem — Writeup by Corwin de Boor (@strikeskids) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

First, we grabbed the solution script from the CSAW problem author and got arbitrary kernel read to work. We discovered a UAF vulnerability if you have multiple file-descriptors open. This UAF is caused by not giving a refcount to the state->channel variable. Using this UAF, we land a buffer allocation on top of an old channel allocation (using realloc so the buffer is not zeroed). This gives us a kernel address-space leak. Now, we land a seq_operations structure on top of another UAF channel. T

**Expected:** gives us a kernel address-space leak.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/rkm/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/rkm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
