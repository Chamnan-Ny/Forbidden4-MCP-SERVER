# tic-tac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AC43BA5E97F9A90`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Binary Exploitation/tic-tac/tic-tac.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/tic-tac/tic-tac.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

200 points Category: Binary Exploitation Tags : #setuid #toctou

## Concept

200 points Category: Binary Exploitation Tags : #setuid #toctou

## Objective

Reproduce the documented solution for tic-tac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The fraction of exploitable time would be small, so I went with a C-program to automate this process within a loop until the race condition was hit. Plan of attack : 1. create a user owned dummy_flag.txt file, with some dummy contents 2. create a symbolic link to the flag.txt file owned by root 3. fork and exec the txtreader binary, redirecting its standard ouput to an output.txt file so we can check if we were successful 4. introduce a minor delay in the parent process (simple busy loop suffice

**Expected:** output.

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Binary Exploitation/tic-tac/tic-tac.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/tic-tac/tic-tac.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
