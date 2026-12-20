# Get aHead

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF4B0F3F4B18BFE2`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Web Exploitation/Get aHead/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Get%20aHead/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Find the flag being held on this server to get ahead of the competition http://mercury.picoctf.net:21939/

## Concept

Find the flag being held on this server to get ahead of the competition http://mercury.picoctf.net:21939/

## Objective

Reproduce the documented solution for Get aHead and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite

## Phases

### exploitation: Solution

Checking out Burp Suite, one of it's main abilities it to intercept and modify requests. Burp Suite Now by inspecting the webpage, we get something that looks like this From here we see that the method that was used for Red was "GET" and for Blue was "POST". We can do more research on these, as they are different HTTP requests. Check out this webpage It makes sense, as we figured earlier that Burp Suite can intercept and change requests. Looking through the list, we see that the second request m

**Expected:** we see that the method that was used for Red was "GET" and for Blue was "POST".

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Web Exploitation/Get aHead/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Get%20aHead/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
