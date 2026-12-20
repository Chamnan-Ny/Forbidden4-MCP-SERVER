# upyx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12459D278201C99A`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/upyx/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This challenge solves a self-modifying verifier in a PyInstaller-and-Cython Windows application through dynamic instrumentation.

## Concept

The supplied executable's PyInstaller layout, Cython extension, and named-pipe communication were checked against the original analysis. The established Frida instrumentation and recovered constant are preserved in the final solver.

## Objective

Reproduce the documented solution for upyx and recover the flag.

## Prerequisites

- The supplied executable's PyInstaller layout, Cython extension, and named-pipe communication were checked against the original analysis. The established Frida instrumentation and recovered constant are preserved in the final solver.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file, frida

## Phases

### analysis: Core Analysis

A filename suffix selects the seed and launches the verifier through named pipes. A token oracle built by hooking Python C API calls recovers the input incrementally and checks the final group.

**Expected:** Input: Challenge.exe
Packaging: PyInstaller + Cython
IPC: Windows named pipes
Instrumentation: Frida Python C API hook
Recovered length: 60 characters
Embedded verifier constant: 960 bytes

### exploitation: Solution and Reproduction

../solve.py instruments a temporary copy of challenge/Challenge.exe and verifies the recovered value. Its default successful output contains only the flag.

```bash
python solve.py
```

**Expected:** output contains only the flag.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Building an oracle at a meaningful runtime boundary was more reliable than porting all obfuscated arithmetic statically.
- Separating instrumentation from final verification prevents false positives.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/upyx/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
