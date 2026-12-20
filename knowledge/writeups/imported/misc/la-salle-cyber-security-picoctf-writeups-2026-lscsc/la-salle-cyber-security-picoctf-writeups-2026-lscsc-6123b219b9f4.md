# picoCTF – Bytemancy 0 (50 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CEF0BB9FA587E9D`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/bytemancy_0.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/bytemancy_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge provides a Python program and asks us to connect to a remote service: When connecting, the program prints: The hint also suggests solving it with a one-liner, which will help with later challenges in the series.

## Concept

The challenge provides a Python program and asks us to connect to a remote service: When connecting, the program prints: The hint also suggests solving it with a one-liner, which will help with later challenges in the series.

## Objective

Reproduce the documented solution for picoCTF – Bytemancy 0 (50 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nc candy-mountain.picoctf.net 60007
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** 101, 101, 101

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** eee

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** eee

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** printf 'eee\n' | nc candy-mountain.picoctf.net 60007

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/bytemancy_0.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/bytemancy_0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
