# Ready Gladiator 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C54E5F86BECE39B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/368

## Concept

Challenge link: https://learn.cylabacademy.org/library/368

## Objective

Reproduce the documented solution for Ready Gladiator 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Checkout the Imp
- Create my own CoreWars warrior
- Get the flag

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/368

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Reverse Engineering, CoreWars
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Can you make a CoreWars warrior that always loses, no ties?
 
Your opponent is the Imp. The source is available here. 

If you wanted to pit the Imp against himself, you could download the Imp and connect to the CoreWars server like this:
nc saturn.picoctf.net 54485 < imp.red

Hints:
 1. CoreWars is a well-established game with a lot of docs and strategy
 2. Experiment with input to the CoreWars handler or create a self-defeating bot

### analysis: Checkout the Imp

I then proceded with looking at the source code for the Imp And then I did a testrun with the Imp playing against itself as suggested in the description

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0]
└─$ nc saturn.picoctf.net 54485 < imp.red
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
Submit your warrior: (enter 'end' when done)

Warrior1:
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end

Rounds: 100
Warrior 1 wins: 0
Warrior 2 wins: 0
Ties: 100
Try again. Your warrior (warrior 1) must lose all rounds, no ties.
```

**Expected:** ;redcode
;name Imp Ex
;assert 1
mov 0, 1
end

### analysis: Create my own CoreWars warrior

Then I started to write to my own warrior, a self-destructive one the kills itself with the dat instruction. After some trial and error with the syntax this became the result which I named looser.red

**Expected:** ;redcode
;name Looser
;assert 1
dat #0, #0
end

### flag_recovery: Get the flag

Finally, I sent my warrior into battle For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0]
└─$ nc saturn.picoctf.net 54485 }
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
