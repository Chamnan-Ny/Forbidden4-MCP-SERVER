# Impromptu GET

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C16FC433F30B6FB`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/web/Impromptu GET/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/web/Impromptu%20GET/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

Going to the link the user will be greeted by a simple Incorrect. message. Following the information given by the problem, the user had to come up with a method to log-in to the page utilising PHP's GET. http://compete.sctf.io/problems/2015q1/impromptuget.php?username=&password= We don't know what the usename or password was though. Looking in the problem again, they give us the router, which could be important. Researching the router given, BRL-04FXP by bRoad Lanner default password, the user would find the default username to be blank and password 0000. http://compete.sctf.io/problems/2015q1/impromptuget.php?username=blank&password=0000 The page would now return: flag: getting_is_fun

## Concept

Going to the link the user will be greeted by a simple Incorrect. message. Following the information given by the problem, the user had to come up with a method to log-in to the page utilising PHP's GET. http://compete.sctf.io/problems/2015q1/impromptuget.php?username=&password= We don't know what the usename or password was though. Looking in the problem again, they give us the router, which could be important. Researching the router given, BRL-04FXP by bRoad Lanner default password, the user would find the default username to be blank and password 0000. http://compete.sctf.io/problems/2015q1/impromptuget.php?username=blank&password=0000 The page would now return: flag: getting_is_fun

## Objective

Reproduce the documented solution for Impromptu GET and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

Going to the link the user will be greeted by a simple Incorrect. message. Following the information given by the problem, the user had to come up with a method to log-in to the page utilising PHP's GET. http://compete.sctf.io/problems/2015q1/impromptuget.php?username=&password= We don't know what the usename or password was though. Looking in the problem again, they give us the router, which could be important. Researching the router given, BRL-04FXP by bRoad Lanner default password, the user w

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/web/Impromptu GET/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/web/Impromptu%20GET/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
