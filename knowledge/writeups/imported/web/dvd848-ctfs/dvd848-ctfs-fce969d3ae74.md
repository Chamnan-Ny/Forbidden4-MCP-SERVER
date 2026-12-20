# Web Gauntlet 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F85D239BC81EAB92`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Web_Gauntlet_2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Web_Gauntlet_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

This website looks familiar... Log in as admin Filtered: or and true false union like = > Hint: sqlite

## Concept

This website looks familiar... Log in as admin Filtered: or and true false union like = > Hint: sqlite

## Objective

Reproduce the documented solution for Web Gauntlet 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Phases

### exploitation: Solution

This is a follow-up for last year's Web Gauntlet. The attached website gives us a standard login form. If we enter credentials we even get the SQL query run on the server. An example after entering user and pass: We can enter a ' sign in both the username and password fields to escape the query: But if we enter one of the filtered entities, we get blocked. We want to login as admin, but entering admin as plaintext gets blocked. The easy bypass is to use || for concatenation and send a'||'dmin as

Documented artifact:
SELECT username, password FROM users WHERE username='user' AND password='pass'

**Expected:** gives us a standard login form.

### exploitation: Solution (command 2)

This is a follow-up for last year's Web Gauntlet. The attached website gives us a standard login form. If we enter credentials we even get the SQL query run on the server. An example after entering user and pass: We can enter a ' sign in both the username and password fields to escape the query: But if we enter one of the filtered entities, we get blocked. We want to login as admin, but entering admin as plaintext gets blocked. The easy bypass is to use || for concatenation and send a'||'dmin as

Documented artifact:
SELECT username, password FROM users WHERE username=''' AND password='''

**Expected:** gives us a standard login form.

### exploitation: Solution (command 3)

This is a follow-up for last year's Web Gauntlet. The attached website gives us a standard login form. If we enter credentials we even get the SQL query run on the server. An example after entering user and pass: We can enter a ' sign in both the username and password fields to escape the query: But if we enter one of the filtered entities, we get blocked. We want to login as admin, but entering admin as plaintext gets blocked. The easy bypass is to use || for concatenation and send a'||'dmin as

Documented artifact:
SELECT username, password FROM users WHERE username='a'||'dmin' AND password='pass'

**Expected:** gives us a standard login form.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Web_Gauntlet_2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Web_Gauntlet_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
