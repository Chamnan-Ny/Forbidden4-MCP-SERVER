# Ernst Echidna (Web, 50pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AA3A8F140B1512D`
> Repository: bl4de/ctf
> Original path: 2016/Google_CTF_2016/Ernst_Echidna_Web_50/README.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/Google_CTF_2016/Ernst_Echidna_Web_50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

Can you hack (url provided) website? The robots.txt sure looks interesting.

## Concept

Can you hack (url provided) website? The robots.txt sure looks interesting.

## Objective

Reproduce the documented solution for Ernst Echidna (Web, 50pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We've got simple web page, which allows us to register an account: Register form: _robots.txt_ reveals one hidden path: At above url there's hidden administration panel and we need to has administration rights to access it. After successful registration a cookie with MD5 hash of our login is set: Simple change cookie content to MD5('admin') and refreshing browser tab allows to access panel: ...and reveals the flag:

**Expected:** Disallow: /admin

## Source

- Repository: `bl4de/ctf`
- Path: `2016/Google_CTF_2016/Ernst_Echidna_Web_50/README.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/Google_CTF_2016/Ernst_Echidna_Web_50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
