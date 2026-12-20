# 236927 - Introduction to Robotics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ADCF62A5E46E0282`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/236927_-_Introduction_to_Robotics.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/236927_-_Introduction_to_Robotics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

I created this awesome site for Introduction to Robotics and hidden a flag in it, it's hidden so well even google won't find it!

## Concept

I created this awesome site for Introduction to Robotics and hidden a flag in it, it's hidden so well even google won't find it!

## Objective

Reproduce the documented solution for 236927 - Introduction to Robotics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl

## Phases

### exploitation: Solution

The challenge name and description are clear references to robots.txt. Let's visit that page:

```bash
root@kali:/media/sf_CTFs/technion/236927_-_Introduction_to_Robotics# curl http://ctf.cs.technion.ac.il:4008/my_very_secret_flag -s | grep cstechnion
<REDACTED_FLAG>
```

**Expected:** root@kali:/media/sf_CTFs/technion/236927_-_Introduction_to_Robotics# curl http://ctf.cs.technion.ac.il:4008/robots.txt
Disallow: /my_very_secret_flag

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/236927_-_Introduction_to_Robotics.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/236927_-_Introduction_to_Robotics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
