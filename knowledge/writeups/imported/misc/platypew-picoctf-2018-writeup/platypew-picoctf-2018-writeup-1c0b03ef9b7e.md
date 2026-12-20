# store

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83296C5877CCCBAA`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/store/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/store/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We started a little store, can you buy the flag? Source. Connect with 2018shell1.picoctf.com 53220.

## Concept

We started a little store, can you buy the flag? Source. Connect with 2018shell1.picoctf.com 53220.

## Objective

Reproduce the documented solution for store and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

Based off the hint, we can assume it's probably an integer overflow. HOWEVER, just by doing _strings_ Don't store the flag in the local binary next time.

```bash
strings store | grep pico
YOUR FLAG IS: <REDACTED_FLAG>
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/store/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/store/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
