# Mr-Worldwide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B05CBE60109BA6D6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/Mr-Worldwide.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Mr-Worldwide.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/40

## Concept

Challenge link: https://learn.cylabacademy.org/library/40

## Objective

Reproduce the documented solution for Mr-Worldwide and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/40

**Expected:** Level: Medium
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY

Description:
A musician left us a message. What's it mean?

Hints:
(None)

### exploitation: Solution

Let's start by checking the contents of the message. Ah, this could be longitude and latitude coordinates for places around the world. Let's use Google Maps to find out what place each coordinate corresponds to. For each city, take the first letter and you have the flag (which should be in CAPITALS). For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Mr_Worldwide]
└─$ cat message.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/Mr-Worldwide.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Mr-Worldwide.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
