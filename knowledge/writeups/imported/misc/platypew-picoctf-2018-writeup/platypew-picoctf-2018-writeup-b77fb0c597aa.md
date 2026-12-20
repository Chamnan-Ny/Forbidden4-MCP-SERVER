# General Warmup 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-570CE1CCD56659C4`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/General Warmup 2/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/General%20Warmup%202/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you convert the number 27 (base 10) to binary (base 2)?

## Concept

Can you convert the number 27 (base 10) to binary (base 2)?

## Objective

Reproduce the documented solution for General Warmup 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We can use Python to convert an integer to a binary number.

```python
>>> bin(27)[2:]
'11011'
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/General Warmup 2/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/General%20Warmup%202/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
