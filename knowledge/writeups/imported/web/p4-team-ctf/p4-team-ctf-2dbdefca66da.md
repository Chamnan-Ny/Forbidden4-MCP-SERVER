# uncomfortable web (web, 300, 78 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A442B935E7D358C1`
> Repository: p4-team/ctf
> Original path: 2016-12-10-seccon-2016-quals/web_300_uncomfortable_web/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/web_300_uncomfortable_web/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 12 10 Seccon 2016 Quals
**Difficulty:** 

## Description

Public 2016 12 10 seccon 2016 quals write-up for uncomfortable web (web, 300, 78 solves).

## Concept

Public 2016 12 10 seccon 2016 quals write-up for uncomfortable web (web, 300, 78 solves).

## Objective

Reproduce the documented solution for uncomfortable web (web, 300, 78 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
After a quick traversal, we notice two interesting things:

* `127.0.0.1:81/select.cgi`
* `127.0.0.1:81/authed/sqlinj/`

First link allows us to get the .htaccess file from `authed` directory, which we can brute and get the login/pass.

As for the second link, the directory's name strongly suggest a sql injection, there are 100 cgi files insides, so we can guess, that only one/few of them actually have sqli in them. 

Let's try to inject `' or '1'='1` into every page:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** The important thing here, is that we urlencode the payload, it wouldn't work otherwise.
In return we get:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Success!

The db turns out to be sqlite, after some fiddling with the `sqlite_master` table, we finally arrive with the final exploit: `<REDACTED_FLAG>`

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-10-seccon-2016-quals/web_300_uncomfortable_web/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/web_300_uncomfortable_web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
