# EasyCTF 2015: An apple a day keeps the dinosaur away? (35)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCCA23C50193AD4F`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/an-apple-a-day-keeps-the-dinosaur-away/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/an-apple-a-day-keeps-the-dinosaur-away/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym We are given a picture of an apple: Applying strings on the file in combination with a grep for easyctf yields the flag: The flag is <REDACTED_FLAG>.

## Concept

by polym We are given a picture of an apple: Applying strings on the file in combination with a grep for easyctf yields the flag: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for EasyCTF 2015: An apple a day keeps the dinosaur away? (35) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file

## Phases

### analysis: Write-up

by polym We are given a picture of an apple: Applying strings on the file in combination with a grep for easyctf yields the flag: The flag is <REDACTED_FLAG>.

```bash
strings -a apple.jpg | grep 'easyctf'
   the flag is <REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/an-apple-a-day-keeps-the-dinosaur-away/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/an-apple-a-day-keeps-the-dinosaur-away/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
