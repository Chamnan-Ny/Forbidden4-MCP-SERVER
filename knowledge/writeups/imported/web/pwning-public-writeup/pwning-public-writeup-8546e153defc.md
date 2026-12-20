# shrine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8288EAB3F9414453`
> Repository: pwning/public-writeup
> Original path: twctf2018/shrine/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/shrine/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We are presented with a simple flask application which renders any content we give it. However, the flask application deletes the config and self objects, and bans any use of '(' or ')' in our template. Our goal is to get app.config['FLAG'].

## Concept

We are presented with a simple flask application which renders any content we give it. However, the flask application deletes the config and self objects, and bans any use of '(' or ')' in our template. Our goal is to get app.config['FLAG'].

## Objective

Reproduce the documented solution for shrine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Flask passes in functions and variables to the jinja template. This includes the config object, but also functions like url\_for. These functions are not deleted, and support getting \_\_globals\_\_ as an item. Therefore, we can just render the template: {{url_for.globals.current_app.config.FLAG}} Because of URL encoding, this means going to http://shrine.chal.ctf.westerns.tokyo/shrine/%7B%7Burl_for.globals.current_app.config.FLAG%7D%7D That gives us the flag. <REDACTED_FLAG>

**Expected:** gives us the flag.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/shrine/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/shrine/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
