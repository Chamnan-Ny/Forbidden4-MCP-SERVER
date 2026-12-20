# TheReverser-Find password

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-919719C0A45D5706`
> Repository: gabimarti/crackmes-solutions
> Original path: crackmes.one/TheReverser-Find_password/b1h0-TheReverser-Find_password.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/TheReverser-Find_password/b1h0-TheReverser-Find_password.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download TheReverser-Find_password from this link.

## Concept

We have a Windows executable, which has no reference to the main() function. We look for the entry point and we follow the different calls where we find a part of the code where it makes calls to the CRT mode and then to the environment variables, and then below there is a call to the exit to the system. It is in this area, before the exit to the system, where the main() function of the program is located, so we rename it as the first starting point. Entering already inside the main() we can quickly identify, and helping ourselves with the decompiler, the area where it shows the messages and asks us for the password. We already have specific points to look at and some variables to rename. If

## Objective

Reproduce the documented solution for TheReverser-Find password and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra's static analysis

## Tools

strings, ghidra

## Phases

### analysis: Ghidra's static analysis

We have a Windows executable, which has no reference to the main() function. We look for the entry point and we follow the different calls where we find a part of the code where it makes calls to the CRT mode and then to the environment variables, and then below there is a call to the exit to the system. It is in this area, before the exit to the system, where the main() function of the program is located, so we rename it as the first starting point. Entering already inside the main() we can qui

**Expected:** shows the messages and asks us for the password.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `crackmes.one/TheReverser-Find_password/b1h0-TheReverser-Find_password.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/TheReverser-Find_password/b1h0-TheReverser-Find_password.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
