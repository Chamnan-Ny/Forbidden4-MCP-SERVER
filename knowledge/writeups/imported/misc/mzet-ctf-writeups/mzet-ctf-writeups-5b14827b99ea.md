# challenge18

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-113F461B7B09549E`
> Repository: mzet-/ctf-writeups
> Original path: hacking-lab.com/webgoat/challenge18.md
> Source: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/hacking-lab.com/webgoat/challenge18.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

While observing AuthCookie for users: We can easily see that AuthCookie is generated from usernames using following formula: 1) 65432 is fixed prefix 2) second part is Caesar cipher with right shift of 1, so 'a' becomes 'b', 'c' becomes' 'd' and so on; but reading characters from end to the beginning So for username alice AuthCookie is equal to: 65432fdjmb

## Concept

While observing AuthCookie for users: We can easily see that AuthCookie is generated from usernames using following formula: 1) 65432 is fixed prefix 2) second part is Caesar cipher with right shift of 1, so 'a' becomes 'b', 'c' becomes' 'd' and so on; but reading characters from end to the beginning So for username alice AuthCookie is equal to: 65432fdjmb

## Objective

Reproduce the documented solution for challenge18 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability:

## Phases

### analysis: Vulnerability:

While observing AuthCookie for users: We can easily see that AuthCookie is generated from usernames using following formula: 1) 65432 is fixed prefix 2) second part is Caesar cipher with right shift of 1, so 'a' becomes 'b', 'c' becomes' 'd' and so on; but reading characters from end to the beginning So for username alice AuthCookie is equal to: 65432fdjmb

**Expected:** webgoat: 65432ubphcfx
aspect: 65432udfqtb

## Source

- Repository: `mzet-/ctf-writeups`
- Path: `hacking-lab.com/webgoat/challenge18.md`
- Commit: `064909ec5c7f2efd92b7d3a78744dddf7d91b8af`
- URL: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/hacking-lab.com/webgoat/challenge18.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
