# core-beta

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FADF7A3A9E41DEE8`
> Repository: mohaka999/qatar-ctf
> Original path: CTFd/themes/core-beta/README.md
> Source: https://github.com/mohaka999/qatar-ctf/blob/ccf61093aec0e1ba87128b12245ddec899a6140d/CTFd/themes/core-beta/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTFd
**Difficulty:** 

## Description

Make sure to use Merge Commits when dealing with the subtree here. For some reason Github's squash and commit uses the wrong line ending which causes issues with the subtree script: https://stackoverflow.com/a/47190256.

## Concept

Make sure to use Merge Commits when dealing with the subtree here. For some reason Github's squash and commit uses the wrong line ending which causes issues with the subtree script: https://stackoverflow.com/a/47190256.

## Objective

Reproduce the documented solution for core-beta and recover the flag.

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
git subtree add --prefix CTFd/themes/core-beta git@github.com:CTFd/core-beta.git main --squash
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
git subtree pull --prefix CTFd/themes/core-beta git@github.com:CTFd/core-beta.git main --squash
```

## Source

- Repository: `mohaka999/qatar-ctf`
- Path: `CTFd/themes/core-beta/README.md`
- Commit: `ccf61093aec0e1ba87128b12245ddec899a6140d`
- URL: https://github.com/mohaka999/qatar-ctf/blob/ccf61093aec0e1ba87128b12245ddec899a6140d/CTFd/themes/core-beta/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
