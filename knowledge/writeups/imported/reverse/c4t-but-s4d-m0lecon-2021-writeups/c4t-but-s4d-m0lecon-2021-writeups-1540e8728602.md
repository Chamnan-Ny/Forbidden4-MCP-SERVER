# Automatic Rejection Machine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5522CB811AED5ADD`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: reverse/Automatic Rejection Machine/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/reverse/Automatic%20Rejection%20Machine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We are given a binary that checks the flag for correctnes, all it does is shuffle the flag and compare the hash of each slice of size 3 (perhaps with some salt, I'm not sure what is a part of the hash and what is not) with some constants. The hash constants didn't seem googlable enough, so I just wrote a simple brute force in cuda.

## Concept

We are given a binary that checks the flag for correctnes, all it does is shuffle the flag and compare the hash of each slice of size 3 (perhaps with some salt, I'm not sure what is a part of the hash and what is not) with some constants. The hash constants didn't seem googlable enough, so I just wrote a simple brute force in cuda.

## Objective

Reproduce the documented solution for Automatic Rejection Machine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

We are given a binary that checks the flag for correctnes, all it does is shuffle the flag and compare the hash of each slice of size 3 (perhaps with some salt, I'm not sure what is a part of the hash and what is not) with some constants. The hash constants didn't seem googlable enough, so I just wrote a simple brute force in cuda.

```bash
nvcc brute.cu -run
```

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `reverse/Automatic Rejection Machine/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/reverse/Automatic%20Rejection%20Machine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
