# AmateursCTF 2024 — one shot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E659793894B50F3A`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/AmateursCTF-2024/Web/amateursctf2024_one_shot.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/AmateursCTF-2024/Web/amateursctf2024_one_shot.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Flask + SQLite app. Each session creates a table table_ containing one row: a random 32-hex password and a searched flag ("you have one shot"). You can search once (LIKE on the password) and guess once. Correct guess → flag; wrong guess → table dropped. Search results only show the first character of each matching row.

## Concept

SQL injection in the query parameter (raw f-string interpolation inside LIKE '%{query}%'). The "one shot" limit doesn't stop data exfiltration because a single injected query can return the whole password.

## Objective

Reproduce the documented solution for AmateursCTF 2024 — one shot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit (one search, then guess)
- Exploit (one search, then guess) (command 2)

## Phases

### exploitation: Exploit (one search, then guess)

The search query becomes: Payload — a UNION ALL chain that returns the password shifted by one char per row, so each row's *first* char (the only char displayed) is one character of the password: Each row substr(password,k,32) displays password[k-1] + *s → parse the 32 X* entries in order, concatenate the first chars, POST it to /guess, get the flag.

Documented artifact:
SELECT password FROM table_ WHERE password LIKE '%%'

### exploitation: Exploit (one search, then guess) (command 2)

The search query becomes: Payload — a UNION ALL chain that returns the password shifted by one char per row, so each row's *first* char (the only char displayed) is one character of the password: Each row substr(password,k,32) displays password[k-1] + *s → parse the 32 X* entries in order, concatenate the first chars, POST it to /guess, get the flag.

Documented artifact:
' AND 0 UNION ALL SELECT substr(password,1,32) FROM table_
         UNION ALL SELECT substr(password,2,32) FROM table_
         ... UNION ALL SELECT substr(password,32,32) FROM table_ --

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/AmateursCTF-2024/Web/amateursctf2024_one_shot.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/AmateursCTF-2024/Web/amateursctf2024_one_shot.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
