# Whitespace

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E22950D221FBB81C`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/Whitespace/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/Whitespace/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

Whitespace ========== https://travis-ci.org/koturn/Whitespace Whitespace interpreter and C-translator.

## Concept

Whitespace ========== https://travis-ci.org/koturn/Whitespace Whitespace interpreter and C-translator.

## Objective

Reproduce the documented solution for Whitespace and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Tanslate Whitespace to C
- Build
- Build (command 2)

## Tools

file

## Phases

### analysis: Tanslate Whitespace to C

Specify -t flag and -o flag. If you don't specify output file with -o, C source code will output stdout.

```bash
./whitespace [Whitespace source file] -t -o out.c
```

**Expected:** output file with -o, C source code will output stdout.

### analysis: Build

Use Makefile. If you want to build with MSVC, use msvc.mk. msvc.mk is written for nmake.

```bash
make
```

### analysis: Build (command 2)

Use Makefile. If you want to build with MSVC, use msvc.mk. msvc.mk is written for nmake.

```bash
nmake /f msvc.mk
```

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/Whitespace/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/Whitespace/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
