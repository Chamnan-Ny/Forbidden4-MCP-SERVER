# Sessions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E9583102C6E10BA`
> Repository: blackviking27/CTFs
> Original path: Ritsec 2021/Web/Sessions_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/Sessions_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ritsec 2021
**Difficulty:** 

## Description

Visiting the website gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful. I looked at the source code of the page and found the creds for the page iroh:iroh After logging in, I looked around the page and found a link to flag but it was just a false link which just Rick rolls you(still can't believe they did that).I tried looking around for the flag but did not get anything. At the end I looked the cookies saved for this website by the browser and found this, sessiontoken=UlN7MG5seV9PbmVfczNzc2lvbl90b2szbn0=. I base64 decoded the value and got the flag

## Concept

Visiting the website gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful. I looked at the source code of the page and found the creds for the page iroh:iroh After logging in, I looked around the page and found a link to flag but it was just a false link which just Rick rolls you(still can't believe they did that).I tried looking around for the flag but did not get anything. At the end I looked the cookies saved for this website by the browser and found this, sessiontoken=UlN7MG5seV9PbmVfczNzc2lvbl90b2szbn0=. I base64 decoded the value and got the flag

## Objective

Reproduce the documented solution for Sessions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Visiting the website gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful. I looked at the source code of the page and found the creds for the page iroh:iroh After logging in, I looked around the page and found a link to flag but it was just a false link which just Rick rolls you(still can't believe they did that).I tried looking around for the flag but did not get anything. At the end I looked the cookies saved for this website by the

**Expected:** gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful.

## Source

- Repository: `blackviking27/CTFs`
- Path: `Ritsec 2021/Web/Sessions_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/Sessions_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
