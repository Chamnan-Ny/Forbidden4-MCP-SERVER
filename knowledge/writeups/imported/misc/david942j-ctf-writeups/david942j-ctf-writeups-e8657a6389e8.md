# UML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B8B5459AB51B090`
> Repository: david942j/ctf-writeups
> Original path: hitcon-2021/uml/release/README.md
> Source: https://github.com/david942j/ctf-writeups/blob/a4d086684a939000286d0876dd29463ccdceea2e/hitcon-2021/uml/release/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon 2021
**Difficulty:** 

## Description

Public hitcon 2021 write-up for UML.

## Concept

Reproduce the documented solution for UML and recover the flag.

## Objective

Reproduce the documented solution for UML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
git submodule status
 a2547651bc896f95a3680a6a0a27401e7c7a1080 linux (v5.15.6)
make ARCH=um defconfig
make ARCH=um
strip -s linux
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
$ tree -L 1
.
├── flag-
├── fs
├── linux
└── run.sh

## Source

- Repository: `david942j/ctf-writeups`
- Path: `hitcon-2021/uml/release/README.md`
- Commit: `a4d086684a939000286d0876dd29463ccdceea2e`
- URL: https://github.com/david942j/ctf-writeups/blob/a4d086684a939000286d0876dd29463ccdceea2e/hitcon-2021/uml/release/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
