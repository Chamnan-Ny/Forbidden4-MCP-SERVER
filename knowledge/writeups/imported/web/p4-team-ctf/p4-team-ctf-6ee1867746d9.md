# illuminati

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9216390A8C1F9891`
> Repository: p4-team/ctf
> Original path: 2016-08-21-bioterra-ctf/illuminati/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-08-21-bioterra-ctf/illuminati/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 08 21 Bioterra CTF
**Difficulty:** 

## Description

ENG PL In the task we get access to a Illuminati recruitment webpage. However the recruitment is closed and we can only send messages to the admin and he might accept us. We could see only our own messages. Our first assumption was that it's some standard XSS attack on the admin, but placing some example XSS payload in the form uncovered an SQL error printed. This meant we have an SQL Injection vulnerability. The form had 2 fields: subject limited to 40 characters (verified server side) message with no length limit Both of them were exploitable with a ". The injection point was an INSERT INTO query, which limited a bit our capabilities. More so that initially we though we have to exploit the

## Concept

ENG PL In the task we get access to a Illuminati recruitment webpage. However the recruitment is closed and we can only send messages to the admin and he might accept us. We could see only our own messages. Our first assumption was that it's some standard XSS attack on the admin, but placing some example XSS payload in the form uncovered an SQL error printed. This meant we have an SQL Injection vulnerability. The form had 2 fields: subject limited to 40 characters (verified server side) message with no length limit Both of them were exploitable with a ". The injection point was an INSERT INTO query, which limited a bit our capabilities. More so that initially we though we have to exploit the

## Objective

Reproduce the documented solution for illuminati and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Illuminati (Web, 200p)

## Tools

python

## Phases

### analysis: Illuminati (Web, 200p)

ENG PL In the task we get access to a Illuminati recruitment webpage. However the recruitment is closed and we can only send messages to the admin and he might accept us. We could see only our own messages. Our first assumption was that it's some standard XSS attack on the admin, but placing some example XSS payload in the form uncovered an SQL error printed. This meant we have an SQL Injection vulnerability. The form had 2 fields: subject limited to 40 characters (verified server side) message

**Expected:** theSubject",concat(
...
,(select whatever we want)))#
...
theSubject",concat(
...
,(select whatever we want)))#

## Source

- Repository: `p4-team/ctf`
- Path: `2016-08-21-bioterra-ctf/illuminati/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-08-21-bioterra-ctf/illuminati/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
