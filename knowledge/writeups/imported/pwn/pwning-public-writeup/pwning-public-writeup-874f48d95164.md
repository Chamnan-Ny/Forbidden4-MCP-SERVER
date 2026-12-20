# neighbor c

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5ADF474DF3DD844A`
> Repository: pwning/public-writeup
> Original path: twctf2018/neighbor_c/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/neighbor_c/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

Neighbor C is a simple amd64 binary that repeatedly copies the user input into a BSS array, and then fprintfs the user input to stderr. However, only the output of stdout is visible over the connection.

## Concept

Neighbor C is a simple amd64 binary that repeatedly copies the user input into a BSS array, and then fprintfs the user input to stderr. However, only the output of stdout is visible over the connection.

## Objective

Reproduce the documented solution for neighbor c and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The fprintf gives us an obvious blind printf vulnerability. We exploit this is two parts. The first step is to redirect stderr to stdout to get output from the printf. This is possible as the stream argument (stderr) to fprintf is being stored on the stack. The plan is to do a partial overwrite of a single byte (using %hhn) through the saved rbp to make the next rbp point to the saved stderr on the stack. After that we do another partial overwrite of 2 bytes through the next saved rbp to modify

**Expected:** gives us an obvious blind printf vulnerability.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/neighbor_c/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/neighbor_c/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
