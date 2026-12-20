# where are the robots

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F944FEBAEC4F476D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Web_Exploitation/where_are_the_robots.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/where_are_the_robots.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/4

## Concept

Challenge link: https://learn.cylabacademy.org/library/4

## Objective

Reproduce the documented solution for where are the robots and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

curl, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/4

**Expected:** Level: Easy
Tags: picoCTF 2019, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ZARATEC/DANNY

Description:
Can you find the robots? 
https://jupiter.challenges.picoctf.org/problem/36474/ or http://jupiter.challenges.picoctf.org:36474

Hints:
1. What part of the website could tell you where the creator doesn't want you to look?

### exploitation: Solution

The name of the challenge and the hint suggests that we should check the robots.txt file. We can use curl for this: Ah, a web page that the site owner doesn't want search engines to include. Let's retrieve it in silent mode (-s) and grep for the flag: And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Web_Exploitation/Where_are_the_robots]
└─$ curl http://jupiter.challenges.picoctf.org:36474/robots.txt
User-agent: *
Disallow: /477ce.html
```

### exploitation: Solution (command 2)

The name of the challenge and the hint suggests that we should check the robots.txt file. We can use curl for this: Ah, a web page that the site owner doesn't want search engines to include. Let's retrieve it in silent mode (-s) and grep for the flag: And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Web_Exploitation/Where_are_the_robots]
└─$ curl -s http://jupiter.challenges.picoctf.org:36474/477ce.html | grep -oE '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Web_Exploitation/where_are_the_robots.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Web_Exploitation/where_are_the_robots.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
