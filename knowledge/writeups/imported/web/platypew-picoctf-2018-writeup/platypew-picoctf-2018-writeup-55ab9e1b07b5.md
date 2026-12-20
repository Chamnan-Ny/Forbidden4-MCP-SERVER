# environ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC3865553CD7BBF5`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/environ/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/environ/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Sometimes you have to configure environment variables before executing a program. Can you find the flag we've hidden in an environment variable on the shell server?

## Concept

Sometimes you have to configure environment variables before executing a program. Can you find the flag we've hidden in an environment variable on the shell server?

## Objective

Reproduce the documented solution for environ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We can use the _printenv_ command to show all the environment variables running in the system. Pipe output to _grep_ and get the flag.

Documented artifact:
# Execute this command in the web shell
$ printenv | grep picoCTF
SECRET_FLAG=<REDACTED_FLAG>

**Expected:** show all the environment variables running in the system.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/environ/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/environ/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
