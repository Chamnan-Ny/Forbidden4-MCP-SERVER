# Mic Check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBC14008035F0E81`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: misc/mic-check/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/misc/mic-check/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** ASIS CTF Quals 2026
**Difficulty:** 

## Description

We are given five readouts drawn from underscores (_), vertical bars (|), slashes (/, \), and a dot (.). The challenge tells us these are vintage LED-style displays and asks us to read each block, convert everything to lowercase, and join the blocks with underscores inside <REDACTED_FLAG>

## Concept

Reproduce the documented solution for Mic Check and recover the flag.

## Objective

Reproduce the documented solution for Mic Check and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Initial Analysis
- Flag

## Phases

### analysis: Initial Analysis

The text looks intimidating at first because each display is spread across three rows. Read row by row, none of it makes sense as a sentence. The key realization is that this is a seven-segment / LED-style font: each character is drawn using a small group of columns stacked across the three rows. So instead of reading horizontally, we read the display vertically — every small group of columns forms one character. For example, this shape is an r: The top and middle rows form the rounded body of t

**Expected:** _
|_|
|\

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- When ASCII art refuses to parse horizontally, try reading it vertically — LED/seven-segment fonts group columns per character across multiple rows.
- Watch for leet-speak digit-for-vowel substitutions (4→a, 3→e, 1→i, 0→o); the flag keeps the digits, but recognizing the words underneath confirms your decode is correct.

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `misc/mic-check/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/misc/mic-check/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
