# CTFtime.org / Quals: Saudi and Oman National Cyber Security CTF / Maria / Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6586123601AB7F1B`
> Repository: url/ctftime-org-093023d7ce
> Original path: https://ctftime.org/writeup/13236
> Source: https://ctftime.org/writeup/13236
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Ctftime Org 093023 D 7 Ce
**Difficulty:** 

## Description

Maria is the only person who can view the flag > > http://{target_ip}/maria/

## Concept

Maria is the only person who can view the flag > > http://{target_ip}/maria/

## Objective

Reproduce the documented solution for CTFtime.org / Quals: Saudi and Oman National Cyber Security CTF / Maria / Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl

## Phases

### exploitation: Solution

curl* will return the following web page. SELECT * FROM nxf8_sessions where ip_address = 'xxx.xxx.xxx.xxx' Welcome to our website Toggle navigation Maria Website Privacy Note: Your IP is stored in our database for a security tracking reasons. Welcome to our website! Say hi to Maria! its the only person who can reveal the flag At the beginning of the HTML page you can find a sql query with your IP address in it. Using the X-FORWARDED-FOR HTTP header that parameter can be manipulated, furthermore

**Expected:** return the following web page.

## Source

- Repository: `url/ctftime-org-093023d7ce`
- Path: `https://ctftime.org/writeup/13236`
- Commit: ``
- URL: https://ctftime.org/writeup/13236

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
