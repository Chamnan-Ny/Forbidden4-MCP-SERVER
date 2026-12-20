# BaneNOR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75897FCAB7C5B819`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/Secretadmin/BaneNOR/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Secretadmin/BaneNOR/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

1. Start by registering a user 2. Login to the user Clicking on the Admin navigation menu shows the following error: Opening DevTools (F12) on Chrome we see that there is a cookie called role. We can change the value from user to admin By refreshing the webpage we see that we have access to the admin panel FLAG: <REDACTED_FLAG>

## Concept

1. Start by registering a user 2. Login to the user Clicking on the Admin navigation menu shows the following error: Opening DevTools (F12) on Chrome we see that there is a cookie called role. We can change the value from user to admin By refreshing the webpage we see that we have access to the admin panel FLAG: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for BaneNOR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. Start by registering a user 2. Login to the user Clicking on the Admin navigation menu shows the following error: Opening DevTools (F12) on Chrome we see that there is a cookie called role. We can change the value from user to admin By refreshing the webpage we see that we have access to the admin panel FLAG: <REDACTED_FLAG>

**Expected:** You are not an admin.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/Secretadmin/BaneNOR/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Secretadmin/BaneNOR/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
