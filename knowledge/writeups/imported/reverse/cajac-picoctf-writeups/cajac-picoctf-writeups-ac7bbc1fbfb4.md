# Ready Gladiator 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96A976BF4BA4E102`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Ready_Gladiator_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/369

## Concept

Challenge link: https://learn.cylabacademy.org/library/369

## Objective

Reproduce the documented solution for Ready Gladiator 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Enter the dwarf warrior
- Get the flag

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/369

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2023, Reverse Engineering, CoreWars
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Can you make a CoreWars warrior that wins?
Your opponent is the Imp. The source is available here. 

If you wanted to pit the Imp against himself, you could download the Imp and connect to the CoreWars server like this:
nc saturn.picoctf.net 62741 < imp.red

To get the flag, you must beat the Imp at least once out of the many rounds.

Hints:
 1. You may be able to find a viable warrior in beginner docs

### analysis: Enter the dwarf warrior

I found a warrior called 'The dwarf' and decided to try it out as an opponent to 'The Imp'

**Expected:** ;redcode
;name The Dwarf
;assert 1
add #4, 3
mov 2, @2
jmp -2
dat #0, #0
end

### flag_recovery: Get the flag

Then I sent the dwarf into battle It won 26 times so I got the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_1]
└─$ nc saturn.picoctf.net 62741 }
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Ready_Gladiator_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
