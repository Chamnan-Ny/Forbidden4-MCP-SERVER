# helpless

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9BE14D4C915C6B7`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2023/misc/helpless/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/misc/helpless/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** DownUnderCTF 2023
**Difficulty:** 

## Description

Contributor: @Foo Solved by: @siunam 293 solves / 100 points Author: hashkitten Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Contributor: @Foo Solved by: @siunam 293 solves / 100 points Author: hashkitten Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for helpless and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find The Flag
- Find The Flag (command 2)

## Tools

python, file

## Phases

### flag_recovery: Find The Flag

In this challenge, we can SSH into the challenge instance: As expected, our shell became Python's help() function. According to Python built-in function help() documentation, this function will display a given module's details. Let's say I wanna view os module details: Wait... What's that interactive shell? Is that less shell? According to GTFOBins, we can read arbitrary files via :e command: Let's read the flag! Flag: <REDACTED_FLAG>

```bash
help> os
Help on module os:

NAME
    os - OS routines for NT or Posix depending on what system we're on.

MODULE REFERENCE
    https://docs.python.org/3.10/library/os.html

    The following documentation is automatically generated from the Python
    source files.  It may be incomplete, incorrect or include features that
    are considered implementation detail and may vary between Python
    implementations.  When in doubt, consult the module reference at the
    location listed above.

DESCRIPTION
    This exports:
      - all functions from posix or nt, e.g. unlink, stat, etc.
      - os.path is either posixpath or ntpath
      - os.name is either 'posix' or 'nt'
      - os.curdir is a string representing the current directory (always '.')
      - os.pardir is a string representing the parent directory (always '..')
:
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/Misc/helpless)-[2023.09.04|22:01:49(HKT)]
└> ssh ductf@2023.ductf.dev -p30022 
ductf@2023.ductf.dev's password: 
<REDACTED_SECRET>
Welcome to Python 3.10's help utility!

If this is your first time using Python, you should definitely check out
the tutorial on the internet at https://docs.python.org/3.10/tutorial/.

Enter the name of any module, keyword, or topic to get help on writing
Python programs and using Python modules.  To quit this help utility and
return to the interpreter, just type "quit".

To get a list of available modules, keywords, symbols, or topics, type
"modules", "keywords", "symbols", or "topics".  Each module also comes
with a one-line summary of what it does; to list the modules whose name
or summary contain a given string such as "spam", type "modules spam".

help>

### flag_recovery: Find The Flag (command 2)

In this challenge, we can SSH into the challenge instance: As expected, our shell became Python's help() function. According to Python built-in function help() documentation, this function will display a given module's details. Let's say I wanna view os module details: Wait... What's that interactive shell? Is that less shell? According to GTFOBins, we can read arbitrary files via :e command: Let's read the flag! Flag: <REDACTED_FLAG>

```bash
Examine: /home/ductf/flag.txt
<REDACTED_FLAG>
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
~
/home/ductf/flag.txt (file 2 of 2) (END)
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/Misc/helpless)-[2023.09.04|22:01:49(HKT)]
└> ssh ductf@2023.ductf.dev -p30022 
ductf@2023.ductf.dev's password: 
<REDACTED_SECRET>
Welcome to Python 3.10's help utility!

If this is your first time using Python, you should definitely check out
the tutorial on the internet at https://docs.python.org/3.10/tutorial/.

Enter the name of any module, keyword, or topic to get help on writing
Python programs and using Python modules.  To quit this help utility and
return to the interpreter, just type "quit".

To get a list of available modules, keywords, symbols, or topics, type
"modules", "keywords", "symbols", or "topics".  Each module also comes
with a one-line summary of what it does; to list the modules whose name
or summary contain a given string such as "spam", type "modules spam".

help>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2023/misc/helpless/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/misc/helpless/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
