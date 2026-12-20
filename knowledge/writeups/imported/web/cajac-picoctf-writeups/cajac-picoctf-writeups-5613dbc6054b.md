# logon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54D6297BE79A0D00`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Web_Exploitation/logon.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/logon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/46

## Concept

Challenge link: https://learn.cylabacademy.org/library/46

## Objective

Reproduce the documented solution for logon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

curl

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/46

**Expected:** Level: Easy
Tags: picoCTF 2019, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: BOBSON

Description:
The factory is hiding things from all of its users. Can you login as Joe and find what they've been looking at? 

https://jupiter.challenges.picoctf.org/problem/13594/ or http://jupiter.challenges.picoctf.org:13594

Hints:
1. Hmm it doesn't seem to check anyone's password, except for Joe's?

### exploitation: Solution

The hint suggests that there is another authentication mechanism than passwords used. But let's browse to the web site and try to login with username Joe and password Joe anyway. The message displayed is I'm sorry Joe's password is super secure. You're not getting in that way. which again tells us that this is not a question about finding Joe's password. Let's try to login with username admin and password admin instead. The message displayed now is Success: You logged in! Not sure you'll be able

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Web_Exploitation/Logon]
└─$ curl -s -L --cookie admin=True http://jupiter.challenges.picoctf.org:13594/flag | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Web_Exploitation/logon.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/logon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
