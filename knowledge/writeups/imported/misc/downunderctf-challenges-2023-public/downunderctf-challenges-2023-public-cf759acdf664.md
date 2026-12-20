# impossible

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CA4F66669576F95`
> Repository: downunderctf/Challenges_2023_Public
> Original path: misc/impossible/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/misc/impossible/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

impossible ============ Category: misc Difficulty: easy Author: ghostccamm Files: impossible.zip Ports Open: 3000 Lol I thought it would be funny to commit a CTF iceberg taboo and make an unsolvable CTF challenge, then gaslight competitors in support tickets. There is no solution. I don't even know why I published files for this challenge anyway. Author: ghostccamm

## Concept

impossible ============ Category: misc Difficulty: easy Author: ghostccamm Files: impossible.zip Ports Open: 3000 Lol I thought it would be funny to commit a CTF iceberg taboo and make an unsolvable CTF challenge, then gaslight competitors in support tickets. There is no solution. I don't even know why I published files for this challenge anyway. Author: ghostccamm

## Objective

Reproduce the documented solution for impossible and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Going through the published files, the challenge creator forgot to remove the pycache folder in app/utils/. The encryption key can be retrieved from app/utils/pycache/crypto.cpython-310.pyc. Submitting the key on the challenge server will reveal the flag.

**Expected:** reveal the flag.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `misc/impossible/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/misc/impossible/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
