# Search source

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA14E2730FA979B1`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Web_Exploitation/Search_source.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Web_Exploitation/Search_source.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/295 There probably are more ways to solve this challenge, but here are two solutions.

## Concept

Challenge link: https://learn.cylabacademy.org/library/295 There probably are more ways to solve this challenge, but here are two solutions.

## Objective

Reproduce the documented solution for Search source and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Wget solution

## Tools

wget, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/295 There probably are more ways to solve this challenge, but here are two solutions.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
The developer of this website mistakenly left an important artifact in the website source, can you find it?

The website is here

Hints:
1. How could you mirror the website on your local machine so you could use more powerful tools for searching?

### exploitation: Wget solution

An alternative solution is to mirror the entire web site with a tool such as wget as suggested in the hint. Use wget with -m to mirror the site and -P to set the output directory Then use grep to recursively search (-r) for the flag in the directory In this case I'm using Grep for Windows as my tool of choice. For additional information, please see the references below.

**Expected:** D:\Training\CTFs\picoCTF\picoCTF_2022\Web_Exploitation\Search_source>wget -m -P web_site_copy http://saturn.picoctf.net:52523/
SYSTEM_WGETRC = c:/progra~1/wget/etc/wgetrc
syswgetrc = c:\Program Files (x86)\GnuWin32/etc/wgetrc
--2023-07-30 09:29:21--  http://saturn.picoctf.net:52523/
Resolving saturn.picoctf.net... {target_ip}
Connecting to saturn.picoctf.net|{target_ip}|:52523... connected.
HTTP request sent, awaiting response... 200 OK
Length: 15920 (16K) [text/html]
Saving to: `web_site_copy/saturn.picoctf.net+52523/index.html'

100%[============================================================================================================>] 15,920      --.-K/s   in 0.06s

2023-07-30 09:29:22 (269 KB/s) - `web_site_copy/saturn.picoctf.net+52523/index.html' saved [15920/15920]

Loading robots.txt; please ignore errors.
--2023-07-30 09:29:22--  http://saturn.picoctf.net:52523/robots.txt
Reusing existing connection to saturn.picoctf.net:52523.
HTTP request sent, awaiting response..
...
D:\Training\CTFs\picoCTF\picoCTF_2022\Web_Exploitation\Search_source>grep -r picoCTF web_site_copy
web_site_copy/saturn.picoctf.net+52523/css/style.css:/** banner_main <REDACTED_FLAG>

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Web_Exploitation/Search_source.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Web_Exploitation/Search_source.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
