# Teto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3680DA8A60A5FB00`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/Teto/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Teto/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** hard

## Description

This binary-exploitation challenge expands a negative board coordinate into one-bit OR writes and address disclosure.

## Concept

The original binary and source establish the coordinate check, random-number consumption order, and stack-frame changes. The established planner and verified schedules are preserved as analysis material.

## Objective

Reproduce the documented solution for Teto and recover the flag.

## Prerequisites

- The original binary and source establish the coordinate check, random-number consumption order, and stack-frame changes. The established planner and verified schedules are preserved as analysis material.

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

A negative y coordinate ORs one selected bit in adjacent stack data, while width changes disclose PIE, libc, and stack addresses. Predicting the glibc random sequence schedules frame edits across games and reaches a posix_spawn shell path.

**Expected:** Fault: set_cell accepts y == -1
Write primitive: one-bit OR
Leaks: PIE + libc + stack
Schedule source: deterministic glibc rand
Endgame: posix_spawn('/bin/sh')
Mitigations: IBT + SHSTK

### exploitation: Solution and Reproduction

../solve.py loads the verified schedule assets and the TCP endpoint from ../instance.json, automating repeated connections.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A weak one-bit write becomes cumulative when target state and random-number order are predictable.
- Separating schedule construction from transmission was essential for debugging.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/Teto/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Teto/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
