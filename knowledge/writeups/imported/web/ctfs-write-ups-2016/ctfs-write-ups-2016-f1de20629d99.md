# IceCTF-2016 : kitty-70

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99C2AD263B9F1DDB`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/web/kitty-70/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/kitty-70/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

Before running against known hashes, use a hash identifier to get some good guesses at the has algorithm. Start with the most popular hashing algorithms like SHA-256 and Haval because to find a known hash, you'd need a commonly used hash. The website MD5decrypt has a SHA-256 hash cracker so paste the hash into the input. Solve the CAPTCHAs and it should output Vo83*. Use this to login to the website as admin, and the cracked password for the password, and the flag <REDACTED_FLAG> should appear.

## Concept

Before running against known hashes, use a hash identifier to get some good guesses at the has algorithm. Start with the most popular hashing algorithms like SHA-256 and Haval because to find a known hash, you'd need a commonly used hash. The website MD5decrypt has a SHA-256 hash cracker so paste the hash into the input. Solve the CAPTCHAs and it should output Vo83*. Use this to login to the website as admin, and the cracked password for the password, and the flag <REDACTED_FLAG> should appear.

## Objective

Reproduce the documented solution for IceCTF-2016 : kitty-70 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

Before running against known hashes, use a hash identifier to get some good guesses at the has algorithm. Start with the most popular hashing algorithms like SHA-256 and Haval because to find a known hash, you'd need a commonly used hash. The website MD5decrypt has a SHA-256 hash cracker so paste the hash into the input. Solve the CAPTCHAs and it should output Vo83*. Use this to login to the website as admin, and the cracked password for the password, and the flag <REDACTED_FLAG>

**Expected:** output Vo83*.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/web/kitty-70/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/kitty-70/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
