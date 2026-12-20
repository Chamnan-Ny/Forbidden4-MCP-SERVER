# Explanation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB33229BAA18FCCA`
> Repository: corkami/collisions
> Original path: scripts/ShatterTeX/README.md
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/scripts/ShatterTeX/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Scripts to generate Shattered PoCs via pdfLaTeX

## Concept

Scripts to generate Shattered PoCs via pdfLaTeX

## Objective

Reproduce the documented solution for Explanation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./mergeJPG.py yes.jpg no.jpg 612 612 0
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** pdflatex main

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./fixPDF.py main.pdf
```

## Source

- Repository: `corkami/collisions`
- Path: `scripts/ShatterTeX/README.md`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/scripts/ShatterTeX/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
