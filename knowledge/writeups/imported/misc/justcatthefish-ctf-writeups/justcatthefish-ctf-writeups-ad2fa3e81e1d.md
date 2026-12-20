# TI 1337 Plus CE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8DC067907BBBACA`
> Repository: justcatthefish/ctf-writeups
> Original path: 2021-02-08-DiceCTF/ti1337-plusce/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-02-08-DiceCTF/ti1337-plusce/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 02 08 DiceCTF
**Difficulty:** 

## Description

Public 2021 02 08 dicectf write-up for TI 1337 Plus CE.

## Concept

Public 2021 02 08 dicectf write-up for TI 1337 Plus CE.

## Objective

Reproduce the documented solution for TI 1337 Plus CE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** IMPORT_NAME
IMPORT_FROM
IMPORT_STAR

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
$ ./python -Si
Python 3.9.1 (tags/v3.9.1-dirty:1e5d33e, Feb  7 2021, 21:41:31) 
[GCC 10.2.0] on linux
>>> import sys
>>> sys

>>> sys.__doc__  # exits, LOAD_ATTR banned
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
>>> from os import environ
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
LOAD_CONST 'OS routines for NT or Posix depending on '...
STORE_GLOBAL __doc__
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** >>> from posix import environ
>>> environ
environ({'PATH': '/bin:/usr/bin:...', ...})
>>> from sys import *
>>> path
['.', ...]
>>> version_info
sys.version_info(major=3, minor=9, micro=1, releaselevel='final', serial=0)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
>>> from ssy import*
Traceback (most recent call last):
  File "", line 1, in 
  File "ErBT0kQUDyGuWIT42Bw", line 1007, in _find_and_load
  File "ErBT0kQUDyGuWIT42Bw", line 984, in _find_and_load_unlocked
ModuleNotFoundError: No module named 'ssy'
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2021-02-08-DiceCTF/ti1337-plusce/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-02-08-DiceCTF/ti1337-plusce/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
