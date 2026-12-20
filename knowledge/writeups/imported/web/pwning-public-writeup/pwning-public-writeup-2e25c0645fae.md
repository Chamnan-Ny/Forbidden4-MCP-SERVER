# simple auth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8D8298765C6CF55`
> Repository: pwning/public-writeup
> Original path: twctf2018/simple_auth/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/simple_auth/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

http://simpleauth.chal.ctf.westerns.tokyo/ Warmup web challenge. Provide a password that matches the hash to win.

## Concept

http://simpleauth.chal.ctf.westerns.tokyo/ Warmup web challenge. Provide a password that matches the hash to win.

## Objective

Reproduce the documented solution for simple auth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

parse_str is called directly on the query, which lets us set whatever variables we like in the php program. So just set the hashed_password variable to be equal to the hash and we are done. http://simpleauth.chal.ctf.westerns.tokyo/?action=auth&hashed_password=c019f6e5cd8aa0bbbcc6e994a54c757e <REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/simple_auth/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/simple_auth/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
