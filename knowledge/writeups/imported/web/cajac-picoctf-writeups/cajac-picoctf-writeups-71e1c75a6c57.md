# More SQLi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B90AD348994D3445`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Web_Exploitation/More_SQLi.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/More_SQLi.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/358

## Concept

Challenge link: https://learn.cylabacademy.org/library/358

## Objective

Reproduce the documented solution for More SQLi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyze the web page

## Tools

burpsuite

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/358

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2023, Web Exploitation, sql
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Can you find the flag on this website.
Try to find the flag here.

Hints:
1. SQLiLite

### analysis: Analyze the web page

Browse to the web site and we see a login form under the heading Security Challenge. The hint have already told us that we should expect a SQL injection vulnerability but let's try to login with admin:admin and see what happens. The following is returned to us Yes, definitely SQL injection.

**Expected:** username: admin
password: <REDACTED_SECRET>
SQL query: SELECT id FROM users WHERE password = <REDACTED_SECRET>' AND username = 'admin'

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Web_Exploitation/More_SQLi.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/More_SQLi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
