# pico ctf 2018 strings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67435D400BD9B413`
> Repository: guyinatuxedo/nightmare
> Original path: modules/03-beginner_re/pico18_strings/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/pico18_strings/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for pico ctf 2018 strings.

## Concept

Public write-up for pico ctf 2018 strings.

## Objective

Reproduce the documented solution for pico ctf 2018 strings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file strings
strings: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=e337b489c47492dd5dff90353eb227b4e7e69028, not stripped
./strings
Have you ever used the 'strings' function? Check out the man pages!
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
strings strings | grep {
<REDACTED_FLAG>
```

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/03-beginner_re/pico18_strings/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/pico18_strings/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
