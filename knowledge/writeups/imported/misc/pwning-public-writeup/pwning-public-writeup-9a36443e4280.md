# misc220 ctfclicker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7B3D002E2165BC5`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/misc220-ctfclicker/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc220-ctfclicker/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

This network service implements a "cookie clicker" style game. The player must earn enough money in 100 rounds of the game to purchase the "flag" item (upon which, the service will send the flag to the player).

## Concept

This network service implements a "cookie clicker" style game. The player must earn enough money in 100 rounds of the game to purchase the "flag" item (upon which, the service will send the flag to the player).

## Objective

Reproduce the documented solution for misc220 ctfclicker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

It appears that you need to find an optimal solution for the game in order to get the flag: we first generated some "decent" action sequences for the game, and never wound up with enough money to purchase the flag. This problem seems amenable to a dynamic programming solution, but DP is for nerds; real hackers brute force. Any allegations that I tried to use DP to solve this problem and miserably failed are unsubstantiated. The attached game.py brute forces an optimal solution to the game via a

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/misc220-ctfclicker/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc220-ctfclicker/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
