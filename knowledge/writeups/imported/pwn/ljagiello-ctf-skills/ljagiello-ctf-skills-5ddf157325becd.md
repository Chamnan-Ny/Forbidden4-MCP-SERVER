# dubblesort — pwnable.tw (300 pts) - Exploit Path — ret2libc via Stack Overflow + Canary Bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-855788E53D5DE457`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/dubblesort.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/dubblesort.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 32-bit bubble-sort program (i386, Full RELRO, PIE, NX, Stack Canary, FORTIFY) built against glibc 2.23. It reads a name, asks how many unsigned integers to sort, reads them into a fixed-size stack buffer, bubble-sorts them, and prints the result.

## Concept

A 32-bit bubble-sort program (i386, Full RELRO, PIE, NX, Stack Canary, FORTIFY) built against glibc 2.23. It reads a name, asks how many unsigned integers to sort, reads them into a fixed-size stack buffer, bubble-sorts them, and prints the result.

## Objective

Apply the documented Exploit Path — ret2libc via Stack Overflow + Canary Bypass technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 32-bit bubble-sort program (i386, Full RELRO, PIE, NX, Stack Canary, FORTIFY) built against glibc 2.23. It reads a name, asks how many unsigned integers to sort, reads them into
- Challenge Overview
- Used by: All 168 solutions (unanimous approach with minor variations)
- Exploit Path — ret2libc via Stack Overflow + Canary Bypass

## Tools

checksec, python

## Phases

### analysis: Recognize Exploit Path — ret2libc via Stack Overflow + Canary Bypass

Used by: All 168 solutions (unanimous approach with minor variations)

### exploitation: Exploit Path — ret2libc via Stack Overflow + Canary Bypass

Apply the documented exploit path — ret2libc via stack overflow + canary bypass technique with challenge-specific parameters and inspect the result.

**Expected:** [0, 0, ..., 0, canary, system, system, ..., system, bin_sh]
    ^--- 24 ---^   ^24     ^--- indices 25..33 ---^     ^34

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/dubblesort.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/dubblesort.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/dubblesort.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/dubblesort.md#exploit-path-ret2libc-via-stack-overflow-canary-bypass

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
