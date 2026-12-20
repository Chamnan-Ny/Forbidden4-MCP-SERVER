# Obedient Cat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF3914BEEEDB3F16`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/obedient-cat/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/obedient-cat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge provides a file named flag. The goal is to read the file from the terminal. This is a warm-up challenge for basic Linux command-line navigation and file inspection.

## Concept

The challenge provides a file named flag. The goal is to read the file from the terminal. This is a warm-up challenge for basic Linux command-line navigation and file inspection.

## Objective

Reproduce the documented solution for Obedient Cat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Walkthrough
- Solution Walkthrough (command 2)
- Flag

## Tools

strings, file

## Phases

### exploitation: Solution Walkthrough

List the files in the challenge directory: The only file is: Since the challenge hint is essentially telling us to read the file, use cat: Output:

```bash
ls
```

**Expected:** flag
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 2)

List the files in the challenge directory: The only file is: Since the challenge hint is essentially telling us to read the file, use cat: Output:

```bash
cat flag
```

**Expected:** flag
...
<REDACTED_FLAG>

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- cat prints the contents of a file to the terminal.
- In beginner CTF challenges, sometimes the goal is simply to practice basic Linux commands and verify that you can inspect files from the command line.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/obedient-cat/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/obedient-cat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
