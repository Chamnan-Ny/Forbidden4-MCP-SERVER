# Deceptive Ports

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7BEF08EAB844469`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/pwnable/Deceptive Ports/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/pwnable/Deceptive%20Ports/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

We start this problem by accessing the port. Once we jump in, we are asked "Are you ready to rumble?" No matter your answer, the battle begins and we face our first enemy, SLUG! After beating SLUG, we continue to face enemies until we reach SID, who has 5 attack compared to our 2. Losing to SID is inevitable, and the game over screen gives us our hint. "If only you were invincible like Boss" Hmmm... There isn't any obvious way to legitimately beat SID, so we have to cheat >:D (http://en.wikipedia.org/wiki/Glossary_of_video_game_terms) "WIKIPEDIA HOW CAN I BE INVINCIBLE" "USE GODMODE" We studiosly type godmode in our next game, and we get +99999999 health! Beating all the bosses is trivial, a

## Concept

We start this problem by accessing the port. Once we jump in, we are asked "Are you ready to rumble?" No matter your answer, the battle begins and we face our first enemy, SLUG! After beating SLUG, we continue to face enemies until we reach SID, who has 5 attack compared to our 2. Losing to SID is inevitable, and the game over screen gives us our hint. "If only you were invincible like Boss" Hmmm... There isn't any obvious way to legitimately beat SID, so we have to cheat >:D (http://en.wikipedia.org/wiki/Glossary_of_video_game_terms) "WIKIPEDIA HOW CAN I BE INVINCIBLE" "USE GODMODE" We studiosly type godmode in our next game, and we get +99999999 health! Beating all the bosses is trivial, a

## Objective

Reproduce the documented solution for Deceptive Ports and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

We start this problem by accessing the port. Once we jump in, we are asked "Are you ready to rumble?" No matter your answer, the battle begins and we face our first enemy, SLUG! After beating SLUG, we continue to face enemies until we reach SID, who has 5 attack compared to our 2. Losing to SID is inevitable, and the game over screen gives us our hint. "If only you were invincible like Boss" Hmmm... There isn't any obvious way to legitimately beat SID, so we have to cheat >:D (http://en.wikipedi

**Expected:** gives us our hint.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/pwnable/Deceptive Ports/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/pwnable/Deceptive%20Ports/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
