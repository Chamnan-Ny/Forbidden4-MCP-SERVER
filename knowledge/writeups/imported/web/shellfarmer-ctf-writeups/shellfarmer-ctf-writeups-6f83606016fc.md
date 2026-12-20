# sql

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-837784066F2D4BA6`
> Repository: shellfarmer/ctf-writeups
> Original path: tamuctf2018/sql/solution.md
> Source: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/sql/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Tamuctf 2018
**Difficulty:** 

## Description

I created a login form for my web page. Somehow people are logging in as admin without my password though! Can you fix my login code for me? Simple SQL injection attack bypassing auththentication. Use real_escape_string to sanitise input. Changes:

## Concept

I created a login form for my web page. Somehow people are logging in as admin without my password though! Can you fix my login code for me? Simple SQL injection attack bypassing auththentication. Use real_escape_string to sanitise input. Changes:

## Objective

Reproduce the documented solution for sql and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- sql
- sql (command 2)

## Phases

### analysis: sql

I created a login form for my web page. Somehow people are logging in as admin without my password though! Can you fix my login code for me? Simple SQL injection attack bypassing auththentication. Use real_escape_string to sanitise input. Changes:

Documented artifact:
16 -  $user = $_POST['username'];
17 -  $pass = $_POST['password']; 
16 +  $user = $conn->real_escape_string($_POST['username']);
17 +  $pass = $conn->real_escape_string($_POST['password']);

### analysis: sql (command 2)

I created a login form for my web page. Somehow people are logging in as admin without my password though! Can you fix my login code for me? Simple SQL injection attack bypassing auththentication. Use real_escape_string to sanitise input. Changes:

Documented artifact:
Service Check Succeeded After Attack
flag: <REDACTED_FLAG>

## Source

- Repository: `shellfarmer/ctf-writeups`
- Path: `tamuctf2018/sql/solution.md`
- Commit: `935386f059a37b853669793cc52f68ffcbe3fe97`
- URL: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/sql/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
