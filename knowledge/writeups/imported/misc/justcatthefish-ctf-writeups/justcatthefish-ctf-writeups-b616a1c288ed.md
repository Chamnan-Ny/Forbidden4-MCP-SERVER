# Backend challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FF089470E606AD6`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-09-17-0CTF/backend/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/backend/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 09 17 0 CTF
**Difficulty:** 

## Description

The solution was to simply embed a byte array into the .text section. This can be done with the following instruction: Which one can figure out by compiling the following .c file using clang -S -emit-llvm test.c:

## Concept

The solution was to simply embed a byte array into the .text section. This can be done with the following instruction: Which one can figure out by compiling the following .c file using clang -S -emit-llvm test.c:

## Objective

Reproduce the documented solution for Backend challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
@x = dso_local global i8 0, section ".text", align 1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
__attribute__ ((section(".text")))
char x = 0;

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-09-17-0CTF/backend/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/backend/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
