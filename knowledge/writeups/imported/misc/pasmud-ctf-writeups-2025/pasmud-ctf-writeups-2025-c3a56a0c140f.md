# Student-to-reviewer handoff · Lab 03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4E5902F7B0B82F1`
> Repository: pasmud/ctf-writeups-2025
> Original path: examples/03-shelf-handoff.md
> Source: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/examples/03-shelf-handoff.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

From the repository root, use a new handoff-03 directory. Record the manifest before inspecting the evidence. The final command copies this completed example report into the package.

## Concept

From the repository root, use a new handoff-03 directory. Record the manifest before inspecting the evidence. The final command copies this completed example report into the package.

## Objective

Reproduce the documented solution for Student-to-reviewer handoff · Lab 03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Student: prepare the package
- Reviewer: verify, then reproduce

## Tools

python

## Phases

### analysis: Student: prepare the package

From the repository root, use a new handoff-03 directory. Record the manifest before inspecting the evidence. The final command copies this completed example report into the package.

```bash
mkdir handoff-03 &&
python3 fixtures.py --lab 03 handoff-03/evidence &&
python3 manifest.py create handoff-03/evidence handoff-03/manifest.json &&
cp examples/03-shelf-handoff-report.md handoff-03/report.md
```

### analysis: Reviewer: verify, then reproduce

Use the received package, represented here by handoff-03. From the repository root, copy it into a new review-03 directory for examination. In this example the repository baseline is the reviewer's independently held copy of the expected manifest. Compare it with the submitted manifest before verifying the received evidence: Expect Verified 2 files. If either check fails, stop the findings review and record the discrepancy before requesting a fresh transfer. Do not create a replacement manifest

```bash
mkdir review-03 &&
cp -R handoff-03/. review-03/ &&
cmp examples/03-shelf-handoff-manifest.json review-03/manifest.json &&
python3 manifest.py verify review-03/evidence review-03/manifest.json
```

**Fallback:** If either check fails, stop the findings review and record the discrepancy before requesting a fresh transfer.

## Source

- Repository: `pasmud/ctf-writeups-2025`
- Path: `examples/03-shelf-handoff.md`
- Commit: `51aa278b36f11ed90c72c1b959932c0f25e618f1`
- URL: https://github.com/pasmud/ctf-writeups-2025/blob/51aa278b36f11ed90c72c1b959932c0f25e618f1/examples/03-shelf-handoff.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
