# Does Linux Dream of Windows?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF7CB26C04DF1C62`
> Repository: p4-team/ctf
> Original path: 2020-09-19-tokyowesterns/does_linux_dream_of_windows/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/does_linux_dream_of_windows/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020 09 19 Tokyowesterns
**Difficulty:** 

## Description

By looking at headers we can see that the application is running on linux: Server: Apache/2.4.41 (Ubuntu) and by examining config files we discover that the c# code is being run using mono framework.

## Concept

By looking at headers we can see that the application is running on linux: Server: Apache/2.4.41 (Ubuntu) and by examining config files we discover that the c# code is being run using mono framework.

## Objective

Reproduce the documented solution for Does Linux Dream of Windows? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Observation 2

## Tools

file

## Phases

### analysis: Observation 2

Let's take a look at the hint given by organisers: That link points to http://dream.chal.ctf.westerns.tokyo/INDEX.HTM - notice the capital letters. W can try different combinations of all the files available in web service and notice that all of the names are case-insensitive. There is no module responsible for that in apache config, so we can guess all the magic happens on filesystem level and we need to find some FSapache mismatch. Trying to read source files with one letter changed to capital

Documented artifact:
<REDACTED_FLAG>

**Expected:** Hint2 (2020-09-19 20:00:00 UTC): Did you try "Back To Top" from upload.aspx? What's happening?

## Source

- Repository: `p4-team/ctf`
- Path: `2020-09-19-tokyowesterns/does_linux_dream_of_windows/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/does_linux_dream_of_windows/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
