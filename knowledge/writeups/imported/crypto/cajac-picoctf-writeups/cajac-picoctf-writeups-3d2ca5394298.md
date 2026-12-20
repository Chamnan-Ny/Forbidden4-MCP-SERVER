# Tapping

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C40464BBD6015129`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/Tapping.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Tapping.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/21

## Concept

Challenge link: https://learn.cylabacademy.org/library/21

## Objective

Reproduce the documented solution for Tapping and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/21

**Expected:** Level: Medium
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY
 
Description:
Theres tapping coming in from the wires. What's it saying 

nc jupiter.challenges.picoctf.org 21610.

Hints:
1. What kind of encoding uses dashes and dots?
2. The flag is in the format <REDACTED_FLAG>

### exploitation: Solution

Tapping, dashes and dots - that ought to mean morse code. Let's connect to the server and find out. Yes, that looks like morse code (apart from the curly braces). To decode it we can use an online service such as the one from OnlineConversion.com. Copy and paste the output above to the lower part of the web site under Convert morse code back into English. Then press Translate! and the flag will be shown. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Tapping]
└─$ nc jupiter.challenges.picoctf.org 21610
.--. .. -.-. --- -.-. - ..-. { -- ----- .-. ... ...-- -.-. ----- -.. ...-- .---- ... ..-. ..- -. ...-- ----. ----- ..--- ----- .---- ----. ..... .---- ----. }
```

**Expected:** output above to the lower part of the web site under Convert morse code back into English.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/Tapping.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Tapping.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
