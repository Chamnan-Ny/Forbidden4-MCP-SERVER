# tic-tac picoCTF 2023 Solution - picoctf 2023 tic tac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD7995E06EC6AAAC`
> Repository: url/picoctfsolutions-com-15cc2d7ece
> Original path: https://picoctfsolutions.com/picoctf-2023-tic-tac
> Source: https://picoctfsolutions.com/picoctf-2023-tic-tac
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A SUID binary opens a file with ifstream, then calls stat() on the same path to verify the file's owner matches the current user (st_uid == getuid()). Exploit the TOCTOU (Time-Of-Check Time-Of-Use) race condition by swapping a symlink between the open and the stat() ownership check to read the protected flag file.

## Concept

A SUID binary opens a file with ifstream, then calls stat() on the same path to verify the file's owner matches the current user (st_uid == getuid()). Exploit the TOCTOU (Time-Of-Check Time-Of-Use) race condition by swapping a symlink between the open and the stat() ownership check to read the protected flag file.

## Objective

Apply the documented picoctf 2023 tic tac technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A SUID binary opens a file with ifstream, then calls stat() on the same path to verify the file's owner matches the current user (st_uid == getuid()). Exploit the TOCTOU (Time-Of-C
- picoctf 2023 tic tac

## Tools

file

## Phases

### analysis: Recognize picoctf 2023 tic tac

A SUID binary opens a file with ifstream, then calls stat() on the same path to verify the file's owner matches the current user (st_uid == getuid()). Exploit the TOCTOU (Time-Of-Check Time-Of-Use) race condition by swapping a symlink between the open and the stat() ownership check to read the protected flag file.

### exploitation: picoctf 2023 tic tac

Apply the documented picoctf 2023 tic tac technique with challenge-specific parameters and inspect the result.

```bash
ssh
 
@

 -p
```

### analysis: picoctf 2023 tic tac (implementation 2)

Apply the documented picoctf 2023 tic tac technique with challenge-specific parameters and inspect the result.

**Expected:** find
 /
 -perm
 -4000
 2>
/dev/null
 |
 head
 -20

## Source

- Repository: `url/picoctfsolutions-com-15cc2d7ece`
- Path: `https://picoctfsolutions.com/picoctf-2023-tic-tac`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-tic-tac

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
