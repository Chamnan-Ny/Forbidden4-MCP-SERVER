# what's a net cat?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81FB41084B3C1405`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/whats_a_net_cat.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/whats_a_net_cat.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/34

## Concept

Challenge link: https://learn.cylabacademy.org/library/34

## Objective

Reproduce the documented solution for what's a net cat? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/34

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY TUNITIS

Description:
Using netcat (nc) is going to be pretty important. 

Can you connect to jupiter.challenges.picoctf.org at port 64287 to get the flag?

Hints:
1. nc tutorial

### exploitation: Solution

This is basically a tutorial in the basic usage of nc (i.e. netcat). For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/What's_a_net_cat]
└─$ nc jupiter.challenges.picoctf.org 64287
You're on your way to becoming the net cat master
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/whats_a_net_cat.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/whats_a_net_cat.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
