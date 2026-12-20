# CanYouGuessIt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BABB1EB8852C18DC`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/zer0pts-2020/CanYouGuessIt/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/zer0pts-2020/CanYouGuessIt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020
**Difficulty:** 

## Description

basename() ignores invalid bytes at the end of path (/config.php/%ff returns config.php) Invalid chars at the end of the path bypasses the regex. Final Payload:

## Concept

basename() ignores invalid bytes at the end of path (/config.php/%ff returns config.php) Invalid chars at the end of the path bypasses the regex. Final Payload:

## Objective

Reproduce the documented solution for CanYouGuessIt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Can You Guess It?

## Phases

### analysis: Can You Guess It?

basename() ignores invalid bytes at the end of path (/config.php/%ff returns config.php) Invalid chars at the end of the path bypasses the regex. Final Payload:

**Expected:** http://{target_ip}:8003/index.php/config.php/%ff?source

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/zer0pts-2020/CanYouGuessIt/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/zer0pts-2020/CanYouGuessIt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
