# MD5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32EB9B7A7297DAA7`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/crypto/MD5/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/MD5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

After been given an MD5 hash the user could either attempt to brute-force it, or utilise an online service to attempt to find the plain-text matching the hashed one. Attempting to bruteforce it would take several hours depending on software utilised, and thus using an online database is the best option between the two (or at least worth a try). Simply pasting the MD5 into HashKiller.co.uk the user receives the flag.

## Concept

After been given an MD5 hash the user could either attempt to brute-force it, or utilise an online service to attempt to find the plain-text matching the hashed one. Attempting to bruteforce it would take several hours depending on software utilised, and thus using an online database is the best option between the two (or at least worth a try). Simply pasting the MD5 into HashKiller.co.uk the user receives the flag.

## Objective

Reproduce the documented solution for MD5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

After been given an MD5 hash the user could either attempt to brute-force it, or utilise an online service to attempt to find the plain-text matching the hashed one. Attempting to bruteforce it would take several hours depending on software utilised, and thus using an online database is the best option between the two (or at least worth a try). Simply pasting the MD5 into HashKiller.co.uk the user receives the flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/crypto/MD5/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/MD5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
