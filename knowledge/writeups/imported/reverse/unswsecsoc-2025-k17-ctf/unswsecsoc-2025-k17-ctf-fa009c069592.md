# seb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8AECC23ADE1CCB4`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: reversing/seb/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/reversing/seb/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

decode_flag() calls op(), which checks /proc and exits if any other processes are running. This can be bypassed by patching op() to just immediately return 1. Alternatively, you could run the program in a chroot jail with a fake /proc directory. The flag can then be obtained by inspecting the register values in GDB after decode_flag() is called in main(). decode_flag() is heavily obfuscated, so reversing it direcly is unlikely to be fruitful.

## Concept

decode_flag() calls op(), which checks /proc and exits if any other processes are running. This can be bypassed by patching op() to just immediately return 1. Alternatively, you could run the program in a chroot jail with a fake /proc directory. The flag can then be obtained by inspecting the register values in GDB after decode_flag() is called in main(). decode_flag() is heavily obfuscated, so reversing it direcly is unlikely to be fruitful.

## Objective

Reproduce the documented solution for seb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- safe exam browser

## Tools

gdb

## Phases

### analysis: safe exam browser

Description:

**Expected:** i love academic misconduct

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `reversing/seb/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/reversing/seb/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
