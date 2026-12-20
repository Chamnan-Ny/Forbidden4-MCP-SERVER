# FANTASY CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36EA9F0F58DBE897`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2025/General_Skills/FANTASY_CTF.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/FANTASY_CTF.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/471

## Concept

Challenge link: https://learn.cylabacademy.org/library/471

## Objective

Reproduce the documented solution for FANTASY CTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Get the flag

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/471

**Expected:** Level: Easy
Points: 10
Tags: General Skills, picoCTF 2025, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
Play this short game to get familiar with terminal applications and some of the most 
important rules in scope for picoCTF.

Connect to the program with netcat:
$ nc verbal-sleep.picoctf.net 55716

Hints:
1. When a choice is presented like [a/b/c], choose one, for example: 
   c and then press Enter.

### exploitation: Solution

We start by connecting with netcat

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/FANTASY_CTF]
└─$ nc verbal-sleep.picoctf.net 55716
FANTASY CTF SIMULATION

The simulation begins in the private room of Eibhilin, a bright, young student.
The room is dimly lit, with the glow of her multiple monitors casting an
electric blue hue on the walls. Around the room are posters of vintage movies
from the MCU — ancient guardians from another age staring down like digital
sentinels.

---
(Press Enter to continue...)
---
```

### flag_recovery: Get the flag

You get the flag by playing the game, i.e. choosing A) *Play the game* For additional information, please see the references below.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/FANTASY_CTF]
└─$ nc verbal-sleep.picoctf.net 55716
FANTASY CTF SIMULATION

The simulation begins in the private room of Eibhilin, a bright, young student.
The room is dimly lit, with the glow of her multiple monitors casting an
electric blue hue on the walls. Around the room are posters of vintage movies
from the MCU — ancient guardians from another age staring down like digital
sentinels.

---
(Press Enter to continue...)
---

Options:
A) *Play the game*
B) *Search the Ether for the flag*
[a/b] > a

"Good choice, Ei," Nyx says, "You never want to share flags or artifact
downloads."

---
(Press Enter to continue...)
---

 Playing the Game
Playing the Game: 100%|██████████████████████████████████████ [time left: 00:00]
Playing the Game completed successfully!

---
(Press Enter to continue...)
---

"That was fun!" Eibhilin exclaims, "I found the flag!"

---
(Press Enter to continue...)
---

Nyx says, "Great job, Ei!

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2025/General_Skills/FANTASY_CTF.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/FANTASY_CTF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
