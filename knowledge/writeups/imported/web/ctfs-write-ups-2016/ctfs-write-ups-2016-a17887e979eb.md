# IceCTF-2016 : miners-65

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D513F5761AF54BCE`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/web/miners-65/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/miners-65/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

The description of this challenge indicates the database is empty (no accounts). PHP won't return anything if the number of resulting rows is one, but if it gets anything back, it will show you the flag. The UNION keyword in SQL combines two SELECT statements (e.g. SELECT firstnames FROM users WHERE age=18 UNION SELECT firstnames FROM users WHERE age=64 which returns the firstnames of all users of of age 18 or 64. So, if the login can be tricked into returning a match for the username and password (0 results) and some numbers, it will print our flag. The query SELECT * FROM users WHERE username='' UNION SELECT 1,2,3# should work. Notice the # at the end denotes a comment, so nothing will be

## Concept

The description of this challenge indicates the database is empty (no accounts). PHP won't return anything if the number of resulting rows is one, but if it gets anything back, it will show you the flag. The UNION keyword in SQL combines two SELECT statements (e.g. SELECT firstnames FROM users WHERE age=18 UNION SELECT firstnames FROM users WHERE age=64 which returns the firstnames of all users of of age 18 or 64. So, if the login can be tricked into returning a match for the username and password (0 results) and some numbers, it will print our flag. The query SELECT * FROM users WHERE username='' UNION SELECT 1,2,3# should work. Notice the # at the end denotes a comment, so nothing will be

## Objective

Reproduce the documented solution for IceCTF-2016 : miners-65 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

The description of this challenge indicates the database is empty (no accounts). PHP won't return anything if the number of resulting rows is one, but if it gets anything back, it will show you the flag. The UNION keyword in SQL combines two SELECT statements (e.g. SELECT firstnames FROM users WHERE age=18 UNION SELECT firstnames FROM users WHERE age=64 which returns the firstnames of all users of of age 18 or 64. So, if the login can be tricked into returning a match for the username and passwo

**Expected:** return anything if the number of resulting rows is one, but if it gets anything back, it will show you the flag.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/web/miners-65/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/miners-65/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
