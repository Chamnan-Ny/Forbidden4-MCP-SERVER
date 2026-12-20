# plumbing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B5EE53C939697E6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/plumbing.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/plumbing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/48

## Concept

Challenge link: https://learn.cylabacademy.org/library/48

## Objective

Reproduce the documented solution for plumbing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

netcat, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/48

**Expected:** Level: Medium
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX FULTON/DANNY TUNITIS

Description:
Sometimes you need to handle process data outside of a file.

Can you find a way to keep the output from this program and search for the flag? 

Connect to jupiter.challenges.picoctf.org 7480.

Hints:
1. Remember the flag format is <REDACTED_FLAG>
2. What's a pipe? No not that kind of pipe... This kind

### exploitation: Solution

Let's connect to the server with nc and see what we get: OK, too much output. Let's grep for the flag. And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Plumbing]
└─$ nc jupiter.challenges.picoctf.org 7480
Not a flag either
Again, I really don't think this is a flag
I don't think this is a flag either
This is defintely not a flag
Again, I really don't think this is a flag
Not a flag either
I don't think this is a flag either
Again, I really don't think this is a flag
Again, I really don't think this is a flag
This is defintely not a flag
This is defintely not a flag
This is defintely not a flag
This is defintely not a flag
Not a flag either
Again, I really don't think this is a flag
Not a flag either
```

**Expected:** output.

### exploitation: Solution (command 2)

Let's connect to the server with nc and see what we get: OK, too much output. Let's grep for the flag. And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Plumbing]
└─$ nc jupiter.challenges.picoctf.org 7480 | grep picoCTF
<REDACTED_FLAG>
```

**Expected:** output.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/plumbing.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/plumbing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
