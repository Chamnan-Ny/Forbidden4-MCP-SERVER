# Suntrail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40195150FC24AB88`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: suntrail-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/suntrail-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The SHIFTSTATE section declares three output columns: state 0, state 1 (Shift), and state 2. In the LAYOUT rows, the code point after the Caps value corresponds to state 0; the next code point corresponds to state 1. For example: 2198 is ↘, 0073 is s, and -1 means there is no output for state 2. The Shift outputs, placed back on their physical key rows, are: In layout order, the non-space characters are swesuuqr_c}n{tyks. The arrow layer and the filename point toward following the keyboard layout, but the Shift characters are best treated as a pool: their row order is not the flag order.

## Concept

The SHIFTSTATE section declares three output columns: state 0, state 1 (Shift), and state 2. In the LAYOUT rows, the code point after the Caps value corresponds to state 0; the next code point corresponds to state 1. For example: 2198 is ↘, 0073 is s, and -1 means there is no output for state 2. The Shift outputs, placed back on their physical key rows, are: In layout order, the non-space characters are swesuuqr_c}n{tyks. The arrow layer and the filename point toward following the keyboard layout, but the Shift characters are best treated as a pool: their row order is not the flag order.

## Objective

Reproduce the documented solution for Suntrail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Inspecting the layout
- Recovering the flag
- Reproducing the result
- Result

## Tools

python, file

## Phases

### analysis: Inspecting the layout

The SHIFTSTATE section declares three output columns: state 0, state 1 (Shift), and state 2. In the LAYOUT rows, the code point after the Caps value corresponds to state 0; the next code point corresponds to state 1. For example: 2198 is ↘, 0073 is s, and -1 means there is no output for state 2. The Shift outputs, placed back on their physical key rows, are: In layout order, the non-space characters are swesuuqr_c}n{tyks. The arrow layer and the filename point toward following the keyboard layou

**Expected:** 10  Q  0  2198  0073  -1
...
Q W E R T       A S D F G H       Z X C V B N
s w e s u       u q r _ c }       n { t y k s

### flag_recovery: Recovering the flag

The character pool contains the opening <REDACTED_FLAG>. The remaining letters and punctuation can be arranged as qwerty_sucks, a keyboard-themed phrase. qwerty names the familiar top letter row, and every Shift output is used exactly once: solve.py extracts the state 1 characters from the layout and checks that the proposed flag uses the same character counts. This confirms the candidate against the file without assuming the entries are already in plaintext order.

**Expected:** <REDACTED_FLAG>

### analysis: Reproducing the result

Python 3.10 or newer is sufficient; the script uses only the standard library. Pass the supplied layout path explicitly: A different .klc file can be passed in the same position.

```bash
python solve.py challenge/suntrail.klc
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `suntrail-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/suntrail-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
