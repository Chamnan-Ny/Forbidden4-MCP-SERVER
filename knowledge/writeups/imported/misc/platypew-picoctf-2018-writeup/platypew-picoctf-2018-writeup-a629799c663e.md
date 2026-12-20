# General Warmup 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-838AC48F58B06605`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/General Warmup 1/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/General%20Warmup%201/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

If I told you your grade was 0x41 in hexadecimal, what would it be in ASCII?

## Concept

If I told you your grade was 0x41 in hexadecimal, what would it be in ASCII?

## Objective

Reproduce the documented solution for General Warmup 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We can use Python to get the ASCII value of _0x41_.

```python
>>> chr(0x41)
'A'
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/General Warmup 1/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/General%20Warmup%201/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
