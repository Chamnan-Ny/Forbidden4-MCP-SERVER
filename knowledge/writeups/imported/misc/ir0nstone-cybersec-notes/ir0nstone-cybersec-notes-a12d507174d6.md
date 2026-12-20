# GOT Overwrite

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB07C89C18B5BCB9`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/got-overwrite/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/got-overwrite/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for GOT Overwrite.

## Concept

Reproduce the documented solution for GOT Overwrite and recover the flag.

## Objective

Reproduce the documented solution for GOT Overwrite and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
char buffer[20];
gets(buffer);
printf(buffer);
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
char buffer[20];
gets(buffer);
system(buffer);
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/got-overwrite/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/got-overwrite/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
