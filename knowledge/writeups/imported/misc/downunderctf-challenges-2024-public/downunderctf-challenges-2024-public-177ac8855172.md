# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC291A9663C824D1`
> Repository: downunderctf/Challenges_2024_Public
> Original path: misc/dnadecay/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/misc/dnadecay/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

Public challenges 2024 public write-up for Imported HTML.

## Concept

Public challenges 2024 public write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Go back to your text editor and change all the `missing` to `AT #####` then run it. You should get something like:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
You might realise this flag is referencing the meme `The Mitochondria is the power house of the cell` but with L33T speak and spongebob capitalization (idk what else to call it).

Knowing this, let's go back and try to bruteforce the missing (now marked by `#####`) to get some more reasonable results. Let's do them working backwards.

Changing the last missing line to `GC` gives:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Changing the second last missing line to `GC` gives:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Changing the next missing line to `TA` gives:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Changing the next missing line to `GC` gives:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Changing the next two missing lines to `GC` and `GC` gives:

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `misc/dnadecay/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/misc/dnadecay/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
