# Irish Name Repo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8702F0373A7461B8`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Web Exploitation/Irish Name Repo/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/Irish%20Name%20Repo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

There is a website running at http://2018shell1.picoctf.com:59464 (link) . Do you think you can log us in? Try to see if you can login!

## Concept

There is a website running at http://2018shell1.picoctf.com:59464 (link) . Do you think you can log us in? Try to see if you can login!

## Objective

Reproduce the documented solution for Irish Name Repo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Phases

### exploitation: Solution

looking at the support section of the site, it can be seen that the site uses SQL to store data,this could mean that it is vulnerable to SQL injections going to the login section of the site, it is seen that it accepts a username and password Using the username ' OR '1'='1' --, we get the flag. Working solution solve.py

Documented artifact:
Cannot add name
Hi. I tried adding my favorite Irish person, Conan O'Brien. But I keep getting something called a SQL Error
That's because Conan O'Brien is American.
Admin

### exploitation: Solution (command 2)

looking at the support section of the site, it can be seen that the site uses SQL to store data,this could mean that it is vulnerable to SQL injections going to the login section of the site, it is seen that it accepts a username and password Using the username ' OR '1'='1' --, we get the flag. Working solution solve.py

Documented artifact:
Log In

Username: 
Password:

### exploitation: Solution (command 3)

looking at the support section of the site, it can be seen that the site uses SQL to store data,this could mean that it is vulnerable to SQL injections going to the login section of the site, it is seen that it accepts a username and password Using the username ' OR '1'='1' --, we get the flag. Working solution solve.py

Documented artifact:
Logged in!
Your flag is: <REDACTED_FLAG>

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Web Exploitation/Irish Name Repo/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/Irish%20Name%20Repo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
