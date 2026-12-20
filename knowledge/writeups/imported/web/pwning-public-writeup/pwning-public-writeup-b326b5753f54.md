# web200 nicklesndimes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CBF5DD8D68F19F3`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/web200-nicklesndimes/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/web200-nicklesndimes/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

This challenge is a website running a stripped-down and modified version of "Mellivora", which not coincidentally also powers 9447CTF. We're instructed to gain access to the admin account.

## Concept

This challenge is a website running a stripped-down and modified version of "Mellivora", which not coincidentally also powers 9447CTF. We're instructed to gain access to the admin account.

## Objective

Reproduce the documented solution for web200 nicklesndimes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Most functionality of Mellivora has been gutted. While poking around what was left, we made a couple of observations about the password reset system: 1. It still works in the CTF challenge version of Mellivora. 2. You can reset a user's password given their email, site UID, and the generated reset token that is emailed to that address. 3. The password reset token used by the CTF challenge looks like a MD5 hash, which is at odds with the real Mellivora's use of SHA256. Guessing that this reset to

**Expected:** reveals the admin user as username=admin, email=blackhole@9447.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/web200-nicklesndimes/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/web200-nicklesndimes/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
