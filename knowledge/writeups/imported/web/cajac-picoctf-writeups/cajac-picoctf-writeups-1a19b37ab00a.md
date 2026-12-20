# picobrowser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-129DB3BD795DD2CE`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Web_Exploitation/picobrowser.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/picobrowser.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/9

## Concept

Challenge link: https://learn.cylabacademy.org/library/9

## Objective

Reproduce the documented solution for picobrowser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Curl solution

## Tools

curl

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/9

**Expected:** Level: Medium
Tags: picoCTF 2019, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ARCHIT
 
Description:
This website can be rendered only by picobrowser, go and catch the flag! 

https://jupiter.challenges.picoctf.org/problem/26704/ or http://jupiter.challenges.picoctf.org:26704

Hints:
1. You don't need to download a new web browser

### exploitation: Curl solution

The user-agent is easiest changed with curl. Then we can just grep for the flag:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Web_Exploitation/Picobrowser]
└─$ curl -s -A picobrowser http://jupiter.challenges.picoctf.org:26704/flag | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Web_Exploitation/picobrowser.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/picobrowser.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
