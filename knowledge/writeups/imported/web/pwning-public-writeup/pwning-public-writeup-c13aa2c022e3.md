# web300 giraffes coffee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C308D1CD12AE5C4C`
> Repository: pwning/public-writeup
> Original path: hitcon2015/web300-giraffes-coffee/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/web300-giraffes-coffee/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

First thing we do is go to View Source, which tells us to go look at the source code at index.phps. Although the web interface only lets you register and login, the source code shows that there are functions for "verify" and "reset" which together allow you to reset a user's password. It's clear that our goal is to reset the password for the admin account. Everything seems escaped properly, so we aren't going to get in via SQLi. Instead, look at the reset password functions. reset generates a password reset token which is "mailed" to the IP address that the user originally registered with; passing that token to verify will reset the user's password. The token is generated using mt_rand, whic

## Concept

First thing we do is go to View Source, which tells us to go look at the source code at index.phps. Although the web interface only lets you register and login, the source code shows that there are functions for "verify" and "reset" which together allow you to reset a user's password. It's clear that our goal is to reset the password for the admin account. Everything seems escaped properly, so we aren't going to get in via SQLi. Instead, look at the reset password functions. reset generates a password reset token which is "mailed" to the IP address that the user originally registered with; passing that token to verify will reset the user's password. The token is generated using mt_rand, whic

## Objective

Reproduce the documented solution for web300 giraffes coffee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

First thing we do is go to View Source, which tells us to go look at the source code at index.phps. Although the web interface only lets you register and login, the source code shows that there are functions for "verify" and "reset" which together allow you to reset a user's password. It's clear that our goal is to reset the password for the admin account. Everything seems escaped properly, so we aren't going to get in via SQLi. Instead, look at the reset password functions. reset generates a pa

**Expected:** shows that there are functions for "verify" and "reset" which together allow you to reset a user's password.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/web300-giraffes-coffee/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/web300-giraffes-coffee/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
