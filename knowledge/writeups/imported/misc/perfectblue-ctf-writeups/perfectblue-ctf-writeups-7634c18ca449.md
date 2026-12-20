# Crosslinks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1FCDE2AC15E36CC`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/Hack-A-Sat-Quals-2022/crosslinks/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/crosslinks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

In this challenge, we are given satellite observation data which includes range and range rate data. The task is to figure out which satellite is making these observations.

## Concept

In this challenge, we are given satellite observation data which includes range and range rate data. The task is to figure out which satellite is making these observations.

## Objective

Reproduce the documented solution for Crosslinks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

To solve this, we can brute force through each satellite. For each satellite, we can compute the error of both the range and range rate data. The satellite for which the computed error is the smallest will be the answer. To compute range, we can use the skyfield python library to get each satellie's position at a given time. Then, we simply compute the distance between the two points and take its square of the difference as error. To compute range rate, we note that range rate is computed as the

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/Hack-A-Sat-Quals-2022/crosslinks/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/crosslinks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
