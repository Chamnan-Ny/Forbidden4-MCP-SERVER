# 03 · Shelf reconciliation — worked solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBE3D1459497A811`
> Repository: pasmud/ctf-writeups-2025
> Original path: writeups/03-shelf-reconciliation.md
> Source: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/03-shelf-reconciliation.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for 03 · Shelf reconciliation — worked solution.

## Concept

Public write-up for 03 · Shelf reconciliation — worked solution.

## Objective

Reproduce the documented solution for 03 · Shelf reconciliation — worked solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python3 -  1:
        print("Repeated accepted scans:", *pair, *ids)
PY
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** No accepted scan: A 02 S03
No accepted scan: B 03 no attempt
Unexpected accepted scan: A 03 S05
Repeated accepted scans: A 01 S01 S02

## Source

- Repository: `pasmud/ctf-writeups-2025`
- Path: `writeups/03-shelf-reconciliation.md`
- Commit: `51aa278b36f11ed90c72c1b959932c0f25e618f1`
- URL: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/writeups/03-shelf-reconciliation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
