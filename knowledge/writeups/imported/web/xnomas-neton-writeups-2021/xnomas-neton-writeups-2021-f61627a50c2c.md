# Welcome to Filterland

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BC7398E25D8DCAB`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Welcome_to_Filterland/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Welcome_to_Filterland/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Before opening the site, I usually use my tool to scrape for comments and other stuff: Here is the website: I obviously don't know the password, so time to look at the source code.

## Concept

Before opening the site, I usually use my tool to scrape for comments and other stuff: Here is the website: I obviously don't know the password, so time to look at the source code.

## Objective

Reproduce the documented solution for Welcome to Filterland and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Web enumeration
- check.php

## Tools

burpsuite, file

## Phases

### enumeration: Web enumeration

Before opening the site, I usually use my tool to scrape for comments and other stuff: Here is the website: I obviously don't know the password, so time to look at the source code.

**Expected:** webctf http://{target_ip}:8000/

=============
COMMENTS
=============

[+] 1 :   I have made the file check.php.bak available to you. Please, send me an email if you find something wrong

=============
SCRIPTS
=============

=============
IMAGES
=============

sources:
--------

alts:
-----

===================
INTERESTING HEADERS
===================

Server : Apache/2.4.38 (Debian)

### analysis: check.php

What? After substitution it checks our password? That's right! That is the filter. So how can we do this? Well... Google!

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Welcome_to_Filterland/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Welcome_to_Filterland/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
