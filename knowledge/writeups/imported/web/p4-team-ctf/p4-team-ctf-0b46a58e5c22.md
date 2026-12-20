# Isoar(Web, 31 solves, 150pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2B58C6D496392BF`
> Repository: p4-team/ctf
> Original path: 2018-04-14-midnight-quals/isoar/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-14-midnight-quals/isoar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2018 04 14 Midnight Quals
**Difficulty:** 

## Description

Public 2018 04 14 midnight quals write-up for Isoar(Web, 31 solves, 150pts).

## Concept

Public 2018 04 14 midnight quals write-up for Isoar(Web, 31 solves, 150pts).

## Objective

Reproduce the documented solution for Isoar(Web, 31 solves, 150pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
"The given password occurs as part of 10 out of 1001 known passwords"
"The given password has 0 lowercase characters"
"The given password has the same amount of uppercase characters as 997 out of 1001 known passwords"
"The given password is shorter than 399 out of 1001 known passwords"
"The given password is longer than 155 out of 1001 known passwords"
"The first character of the given password occurs in 137 out of 1001 known passwords"
"The third character of the given password occurs in 83 out of 1001 known passwords"
"2 out of 1001 known passwords are suffixed with the given password"
"The given password has 6 characters"
"The given password has 6 digits"
"The fifth character of the given password occurs in 53 out of 1001 known passwords"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Script to scrap the charset

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Script to finally find the password

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Running all of this finally gave us the password:`H3rHolyP4ssw0rd`
And the flag: `<REDACTED_FLAG>`

## Source

- Repository: `p4-team/ctf`
- Path: `2018-04-14-midnight-quals/isoar/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-14-midnight-quals/isoar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
