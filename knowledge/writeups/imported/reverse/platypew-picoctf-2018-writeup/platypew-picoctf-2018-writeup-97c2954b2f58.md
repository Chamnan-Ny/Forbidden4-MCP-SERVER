# Reversing Warmup 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D34A0A8A17BB567F`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Reversing/Reversing Warmup 2/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/Reversing%20Warmup%202/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you decode the following string dGg0dF93NHNfczFtcEwz from base64 format to ASCII?

## Concept

Can you decode the following string dGg0dF93NHNfczFtcEwz from base64 format to ASCII?

## Objective

Reproduce the documented solution for Reversing Warmup 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
>>> print 'dGg0dF93NHNfczFtcEwz'.decode('base64')
th4t_w4s_s1mpL3
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Reversing/Reversing Warmup 2/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/Reversing%20Warmup%202/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
