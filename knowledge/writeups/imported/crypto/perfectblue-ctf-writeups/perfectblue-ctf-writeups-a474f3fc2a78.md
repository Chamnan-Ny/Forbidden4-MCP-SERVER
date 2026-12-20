# Hobbit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8037AB65D3B6EB05`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/zer0pts-2020/hobbit/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/zer0pts-2020/hobbit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2020
**Difficulty:** 

## Description

Public 2020 write-up for Hobbit.

## Concept

Reproduce the documented solution for Hobbit and recover the flag.

## Objective

Reproduce the documented solution for Hobbit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cd root
find . | fakeroot cpio --create --format='newc' > ../test.cpio
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
0xbeef0000 0xbeef1000 rwxp     1000 0      
0xdead0000 0xdead1000 rwxp     1000 0      
0x7ffffffdd000 0x7fffffffe000 rwxp    21000 0      [stack]
0xffffffffff600000 0xffffffffff601000 r-xp     1000 0      [vsyscall]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** dump binary memory hobbit 0xbeef0000 0xbeef1000
dump binary memory hobbit_data 0xdead0000 0xdead1000

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/zer0pts-2020/hobbit/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/zer0pts-2020/hobbit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
