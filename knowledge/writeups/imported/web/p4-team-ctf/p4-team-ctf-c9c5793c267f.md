# basiq (web, 100, 31 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A90F4CB482E7FA45`
> Repository: p4-team/ctf
> Original path: 2016-12-10-seccon-2016-quals/web_100_basiq/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/web_100_basiq/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 12 10 Seccon 2016 Quals
**Difficulty:** 

## Description

Public 2016 12 10 seccon 2016 quals write-up for basiq (web, 100, 31 solves).

## Concept

Public 2016 12 10 seccon 2016 quals write-up for basiq (web, 100, 31 solves).

## Objective

Reproduce the documented solution for basiq (web, 100, 31 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
user:admin
pass:'or '1'='1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
A quick explaination:

The `id` column has to be set to `admin` otherwise we'd get other players' passwords (shout-out to `<REDACTED_FLAG>`)

`binary pass` makes sure, that the compare is case sensitive.

After a few minutes of work, we got our flag: `<REDACTED_FLAG>`

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-10-seccon-2016-quals/web_100_basiq/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-10-seccon-2016-quals/web_100_basiq/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
