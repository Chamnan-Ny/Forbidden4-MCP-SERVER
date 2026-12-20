# Guesspw (100pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34118E83558B490F`
> Repository: pwning/public-writeup
> Original path: codegate2015/trick100-guesspw/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/trick100-guesspw/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2015
**Difficulty:** 

## Description

We are provided with SSH credentials and a server address. After logging in, we find a home directory for the *guesspw* user with a flag and setuid binary inside. After loading the setuid binary into IDA, it is obvious that static analysis is not the way to go here. We notice that it opens a *password* file, calls *realpath* on something, compares some strings, and has a backdoor that executes */bin/sh*. Using *strace*, we can infer that the binary expects one argument which is passed to *realpath* and then it is opened along with the *password* file. Clearly, the binary is comparing the password file with the contents of the file we specify as an argument. The question is how to *trick* the

## Concept

We are provided with SSH credentials and a server address. After logging in, we find a home directory for the *guesspw* user with a flag and setuid binary inside. After loading the setuid binary into IDA, it is obvious that static analysis is not the way to go here. We notice that it opens a *password* file, calls *realpath* on something, compares some strings, and has a backdoor that executes */bin/sh*. Using *strace*, we can infer that the binary expects one argument which is passed to *realpath* and then it is opened along with the *password* file. Clearly, the binary is comparing the password file with the contents of the file we specify as an argument. The question is how to *trick* the

## Objective

Reproduce the documented solution for Guesspw (100pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, strace

## Phases

### exploitation: Solution

We are provided with SSH credentials and a server address. After logging in, we find a home directory for the *guesspw* user with a flag and setuid binary inside. After loading the setuid binary into IDA, it is obvious that static analysis is not the way to go here. We notice that it opens a *password* file, calls *realpath* on something, compares some strings, and has a backdoor that executes */bin/sh*. Using *strace*, we can infer that the binary expects one argument which is passed to *realpa

**Expected:** user@cg2015-3:/tmp/.foo$ /home/guesspw/guesspw /dev/fd/3
user@\h:\w$ cat /home/guesspw/flag
cheapestflagever

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2015/trick100-guesspw/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/trick100-guesspw/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
