# Boston Key Party CTF 2015: Prudential

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-894816EF76C5F93C`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/school-bus/prudential/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/prudential/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by oyearunpal and polym We are given the php source code and see that the author compares the sha1 hashes of the name and password query parameters: We can force the results for both inputs to be null, e.g. with http://{target_ip}:8001/?name[]=s&password[]=ss so that it results in the following check: The flag is I_think_that_I_just_broke_sha1.

## Concept

by oyearunpal and polym We are given the php source code and see that the author compares the sha1 hashes of the name and password query parameters: We can force the results for both inputs to be null, e.g. with http://{target_ip}:8001/?name[]=s&password[]=ss so that it results in the following check: The flag is I_think_that_I_just_broke_sha1.

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Prudential and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by oyearunpal and polym We are given the php source code and see that the author compares the sha1 hashes of the name and password query parameters: We can force the results for both inputs to be null, e.g. with http://{target_ip}:8001/?name[]=s&password[]=ss so that it results in the following check: The flag is I_think_that_I_just_broke_sha1.

**Expected:** [...]
else if (sha1($_GET['name']) === sha1($_GET['password']))
[...]
...
[...]
else if (sha1(NULL) === sha1(NULL))
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/school-bus/prudential/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/prudential/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
