# findme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FFB4EC4BDAA88AB`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Web_Exploitation/findme.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/findme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/349

## Concept

Challenge link: https://learn.cylabacademy.org/library/349

## Objective

Reproduce the documented solution for findme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/349

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: GEOFFREY NJOGU

Description:
Help us test the form by submiting the username as test and password as test!

The website running here.

Hints:
1. any redirections?

### exploitation: Solution

Browse to the web site but before you login start DevTools in your browser (press F12) and navigate to the Network tab as the hint wants us to look for redirections. In the Network tab make sure you have the Preserve Log option enabled. Then login with test:test!. You will indeed see a number of redirections. HTTP status codes in the 3xx range are redirections. One of the id parameters ends with two equal signs so they are both probably base64 encoded. The '=' is padding in base64. Let's try to

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Web_Explotation/findme]
└─$ echo "cGljb0NURntwcm94aWVzX2Fs" | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Web_Exploitation/findme.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/findme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
