# KnightCTF — Admin Panel (SQLi)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26596F779FA8C219`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: KnightCTF 2026/writeups/KnightCTF-Admin-Panel.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/KnightCTF-Admin-Panel.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** KnightCTF 2026
**Difficulty:** 

## Description

The login endpoint was vulnerable to SQL injection. Using a crafted UNION SELECT, I extracted the flag from a separate flag table. The filter blocked some keywords (WHERE, information_schema) and direct access to the password column, but backtick-quoted identifiers bypassed the filter.

## Concept

The login endpoint was vulnerable to SQL injection. Using a crafted UNION SELECT, I extracted the flag from a separate flag table. The filter blocked some keywords (WHERE, information_schema) and direct access to the password column, but backtick-quoted identifiers bypassed the filter.

## Objective

Reproduce the documented solution for KnightCTF — Admin Panel (SQLi) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Filter Evasion
- Discover Database Name
- Flag Extraction
- Final Payload Used

## Phases

### analysis: Filter Evasion

Direct WHERE and information_schema usage were blocked. Using backtick-quoted identifiers for table and column names allowed access to blocked columns: This returned a value (1337) in the username slot, confirming column access.

**Expected:** UNION SELECT `password`,2 FROM `users` LIMIT 1,1 -- -

### recon: Discover Database Name

To guide enumeration, I retrieved the current database name: Result: chall

**Expected:** UNION SELECT database(),2 -- -

### flag_recovery: Flag Extraction

I guessed a common flag table name and tested columns. flag.value was accessible: Flag: <REDACTED_FLAG>

**Expected:** UNION SELECT value,2 FROM flag -- -

### analysis: Final Payload Used

Author: MR. Umair Date: January 20, 2026 Competition: KnightCTF 2026

Documented artifact:
username = \
password = <REDACTED_SECRET> SELECT value,2 FROM flag -- -

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `KnightCTF 2026/writeups/KnightCTF-Admin-Panel.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/KnightCTF-Admin-Panel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
