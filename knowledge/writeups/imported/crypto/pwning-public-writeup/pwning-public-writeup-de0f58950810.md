# sqrt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BC2073D7A517615`
> Repository: pwning/public-writeup
> Original path: twctf2020/sqrt/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/sqrt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

The provided file contains chall.py and output.txt generated from it. The challenge simply takes the 2^64th power of the flag, modulo a large prime p, and provides us this result (along with p). The solution thus must "simply" perform 64 modular square-roots to find the flag. This is easier said than done, because there exist multiple values that have the property of m^(1<<64) == ct. Thus, we need to find the right one, such that it is an ASCII encoding of a 42 character string starting with <REDACTED_FLAG>

## Concept

The provided file contains chall.py and output.txt generated from it. The challenge simply takes the 2^64th power of the flag, modulo a large prime p, and provides us this result (along with p). The solution thus must "simply" perform 64 modular square-roots to find the flag. This is easier said than done, because there exist multiple values that have the property of m^(1<<64) == ct. Thus, we need to find the right one, such that it is an ASCII encoding of a 42 character string starting with <REDACTED_FLAG>

## Objective

Reproduce the documented solution for sqrt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The provided file contains chall.py and output.txt generated from it. The challenge simply takes the 2^64th power of the flag, modulo a large prime p, and provides us this result (along with p). The solution thus must "simply" perform 64 modular square-roots to find the flag. This is easier said than done, because there exist multiple values that have the property of m^(1<<64) == ct. Thus, we need to find the right one, such that it is an ASCII encoding of a 42 character string starting with TWC

**Expected:** output.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/sqrt/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/sqrt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
