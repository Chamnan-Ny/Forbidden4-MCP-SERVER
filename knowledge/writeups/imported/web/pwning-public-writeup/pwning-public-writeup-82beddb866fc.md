# web300 angryboy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FACCF772F8F8811C`
> Repository: pwning/public-writeup
> Original path: hitcon2016/web300-angryboy/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/web300-angryboy/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

Why my teammate, Angelboy, is so angry? http://{target_ip}:8080/

## Concept

Why my teammate, Angelboy, is so angry? http://{target_ip}:8080/

## Objective

Reproduce the documented solution for web300 angryboy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

strings, file

## Phases

### analysis: Writeup

The page gives us its source, a Java class file. Decompiling it, we find that the page lets us guess a byte of a secret key, but only after we solve a md5 captcha, increasing in difficulty as we recover more and more bytes. When we guess the last byte correctly, the page also gives us a flag encrypted with the md5 hash of our ip + secret key. After we recovered the secret key, we found that decryption didn't work. Apparently, Java's conversion from byte arrays to strings is weird. Running decryp

**Expected:** gives us its source, a Java class file.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/web300-angryboy/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/web300-angryboy/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
