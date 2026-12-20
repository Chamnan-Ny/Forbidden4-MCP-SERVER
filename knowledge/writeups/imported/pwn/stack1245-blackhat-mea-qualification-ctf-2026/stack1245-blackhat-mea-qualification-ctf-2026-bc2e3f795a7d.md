# baiby-pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD21240178FBF917`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/baiby-pwn/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This binary-exploitation challenge combines a negative-index write with glibc file-structure abuse to read the remote flag.

## Concept

The binary protections and array bounds check were reviewed, and GOT plus file-structure offsets were fixed against the libc preserved during the solve. The established staged exploit remains a single automated run.

## Objective

Reproduce the documented solution for baiby-pwn and recover the flag.

## Prerequisites

- The binary protections and array bounds check were reviewed, and GOT plus file-structure offsets were fixed against the libc preserved during the solve. The established staged exploit remains a single automated run.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

A negative index reaches GOT-adjacent data and the stdout structure, creating raw write and address-leak primitives. After deriving libc and stack bases, a setcontext chain reads the directory and flag file.

**Expected:** Protections: Partial RELRO, stack canary, NX, no PIE
Fault: unchecked negative arr[i]
Primitives: GOT write + stdout FSOP leak
Runtime: glibc 2.39
Endgame: setcontext -> open -> getdents -> read

### exploitation: Solution and Reproduction

../solve.py runs the complete exploit using the preserved libc and the TCP endpoint in ../instance.json.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Even a narrow negative index can expand into strong primitives when useful global structures are adjacent.
- Separately validating leaks, writes, and file reads improved reliability.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/baiby-pwn/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
