# My Eyes Burn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1C4F15CF3D76D1F`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: my-eyes-burn-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/my-eyes-burn-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The OEM_3 key starts the sequence with U+0060. Each DEADKEY row takes the current state and a character, then either moves to another state (marked with @) or emits a final character. Starting from U+0060 and following the matching rows gives: The input characters along the path spell <REDACTED_FLAG>. The final mapping to U+2600 (the sun symbol) confirms the end of the chain.

## Concept

The OEM_3 key starts the sequence with U+0060. Each DEADKEY row takes the current state and a character, then either moves to another state (marked with @) or emits a final character. Starting from U+0060 and following the matching rows gives: The input characters along the path spell <REDACTED_FLAG>. The final mapping to U+2600 (the sun symbol) confirms the end of the chain.

## Objective

Reproduce the documented solution for My Eyes Burn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproducing the result
- Result

## Tools

python, file

## Phases

### analysis: Reproducing the result

With Python 3 installed, run the included script from this directory: The script reads challenge/boardwriter.klc by default. A different KLC file can be passed as an argument.

```bash
python solve.py
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `my-eyes-burn-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/my-eyes-burn-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
