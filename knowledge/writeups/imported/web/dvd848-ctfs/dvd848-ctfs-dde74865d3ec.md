# Jotes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2EAB14238E3C606`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/Jotes.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Jotes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

Welcome to our note taking app, I hope you can't see what we're writing A website was attached.

## Concept

Welcome to our note taking app, I hope you can't see what we're writing A website was attached.

## Objective

Reproduce the documented solution for Jotes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, python

## Phases

### exploitation: Solution

Jotes is a cool note taking application that uses TuiCss to create a UI based on ASCII tables, like the old MS-DOS applications. We can register by providing a username and password, then login to view the notes. The application is happy to inform us that "NEWS: We've added new algorithms to JWT verification", pointing us to inspect the token we receive upon login: We can use this token to read the user's notes via a dedicated API: Let's take a closer look at the token: Let's try to modify the u

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/Jotes]
└─$ curl 'https://jwt-notes-web.2024-bq.ctfcompetition.com/login' -X POST -H 'Content-Type: application/json' --data-raw
 '{"username":"test","password":"test"}' -v -s 2>&1 | grep cookie
< set-cookie: auth_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNiwicm9sZSI6InVzZXIiLCJ1c2VybmFtZSI6InRlc3QifQ.q_ixslTATBXTtgTAMgiYnbZCRmxkGJDZ1V_MLWy9_rc; HttpOnly; Path=/; SameSite=Strict
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/Jotes]
└─$ curl 'https://jwt-notes-web.2024-bq.ctfcompetition.com/notes' -H 'Cookie: auth_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNiwicm9sZSI6InVzZXIiLCJ1c2VybmFtZSI6InRlc3QifQ.q_ixslTATBXTtgTAMgiYnbZCRmxkGJDZ1V_MLWy9_rc'
{"notes":[],"success":true}
...
┌──(user@kali3)-[/media/sf_CTFs/google/Jotes]
└─$ python3 ~/utils/web/jwt_tool/jwt_tool.py eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNiwicm9sZSI6InVzZXIiLCJ1c2VybmFtZSI6InRlc3QifQ.q_ixslTATBXTtgTAMgiYnbZCRmxkGJDZ1V_MLWy9_rc

        \   \        \         \          \                    \
   \__   |   |  \     |\__    __| \__    __|                    |
         |   |   \    |      |          |       \         \     |
         |        \   |      |          |    __  \     __  \    |
  \      |      _     |      |          |   |     |   |     |   |
   |     |     / \    |      |          |   |     |   |     |   |
\        |    /   \   |      |          |\        |\        |   |
 \______/ \__/     \__|   \__|      \__| \______/  \______/ \__|
 Version 2.2.7                \______|             @ticarpi

Original JWT:

=====================
Decoded Token Values:
======

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/Jotes.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/Jotes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
