# nginx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43368C674A45EFDD`
> Repository: shellfarmer/ctf-writeups
> Original path: tamuctf2018/nginx/solution.md
> Source: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/nginx/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Tamuctf 2018
**Difficulty:** 

## Description

My friend set up a web server using nginx but he keeps complaining that people are finding files that they are not supposed to be able to get to. Can you fix his configuration file for him? The web root path is incorrect allow access to everything in / Changes:

## Concept

My friend set up a web server using nginx but he keeps complaining that people are finding files that they are not supposed to be able to get to. Can you fix his configuration file for him? The web root path is incorrect allow access to everything in / Changes:

## Objective

Reproduce the documented solution for nginx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nginx
- nginx (command 2)

## Tools

file

## Phases

### analysis: nginx

My friend set up a web server using nginx but he keeps complaining that people are finding files that they are not supposed to be able to get to. Can you fix his configuration file for him? The web root path is incorrect allow access to everything in / Changes:

Documented artifact:
36 -	root /;
36 +	root /usr/share/nginx/html/;

45 -    index /usr/share/nginx/html/index.html;
45 +    index index.html;

### analysis: nginx (command 2)

My friend set up a web server using nginx but he keeps complaining that people are finding files that they are not supposed to be able to get to. Can you fix his configuration file for him? The web root path is incorrect allow access to everything in / Changes:

Documented artifact:
Service Check Succeeded After Attack
flag: <REDACTED_FLAG>

## Source

- Repository: `shellfarmer/ctf-writeups`
- Path: `tamuctf2018/nginx/solution.md`
- Commit: `935386f059a37b853669793cc52f68ffcbe3fe97`
- URL: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/nginx/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
