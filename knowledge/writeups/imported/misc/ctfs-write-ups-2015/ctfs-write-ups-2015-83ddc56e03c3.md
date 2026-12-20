# Boston Key Party CTF 2015: Northeastern Univ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8EC3ED2FD400564`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/school-bus/northeastern-univ/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/northeastern-univ/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by oyearunpal and polym If we look at the given php file we see that the author compares the password with the contents of $flag using strcmp: However, if you compare the result of strcmp using == instead of ===, it might fail. So if we specify the password parameter as an array, e.g. http://{target_ip}:8003/?password[]=, we will get the flag: Flag: Still_better_than_the_d0uble_equals

## Concept

by oyearunpal and polym If we look at the given php file we see that the author compares the password with the contents of $flag using strcmp: However, if you compare the result of strcmp using == instead of ===, it might fail. So if we specify the password parameter as an array, e.g. http://{target_ip}:8003/?password[]=, we will get the flag: Flag: Still_better_than_the_d0uble_equals

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Northeastern Univ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by oyearunpal and polym If we look at the given php file we see that the author compares the password with the contents of $flag using strcmp: However, if you compare the result of strcmp using == instead of ===, it might fail. So if we specify the password parameter as an array, e.g. http://{target_ip}:8003/?password[]=, we will get the flag: Flag: Still_better_than_the_d0uble_equals

```php
if (strcmp($_GET['password'], $flag) == 0)
```

**Expected:** we see that the author compares the password with the contents of $flag using strcmp: However, if you compare the result of strcmp using == instead of ===, it might fail.

**Fallback:** if you compare the result of strcmp using == instead of ===, it might fail.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/school-bus/northeastern-univ/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/northeastern-univ/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
