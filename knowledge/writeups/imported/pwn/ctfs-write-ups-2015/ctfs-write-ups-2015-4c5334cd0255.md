# CodeGate General CTF 2015: Sokoban

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40DD7FA67C414DAA`
> Repository: ctfs/write-ups-2015
> Original path: codegate-ctf-2015/pwnable/sokoban/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/pwnable/sokoban/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Codegate CTF 2015
**Difficulty:** 

## Description

by 0xddaa The problem is a game that called sokoban. lol After we pass the 0 ~ 5 levels, we will enter a menu and choose the game mode. The menu looks like: 1. Go to random infinite challenge mode 2. Go to next stage Next, we opened ida pro and reverse the binary. We can easily see the code like: Then we traced how the return value assigned...... It seems impossible to arrive get_flag(). XD But our goal is very clear, control the EIP and go to get_flag(). We inadvently found the game sometimes generate a blank map in random mode. Then checking the rule of movement, it restrict the character by the element in the map, not the size of map. Therefore, once we get the blank map, we can move the

## Concept

by 0xddaa The problem is a game that called sokoban. lol After we pass the 0 ~ 5 levels, we will enter a menu and choose the game mode. The menu looks like: 1. Go to random infinite challenge mode 2. Go to next stage Next, we opened ida pro and reverse the binary. We can easily see the code like: Then we traced how the return value assigned...... It seems impossible to arrive get_flag(). XD But our goal is very clear, control the EIP and go to get_flag(). We inadvently found the game sometimes generate a blank map in random mode. Then checking the rule of movement, it restrict the character by the element in the map, not the size of map. Therefore, once we get the blank map, we can move the

## Objective

Reproduce the documented solution for CodeGate General CTF 2015: Sokoban and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

ida

## Phases

### analysis: Write-up

by 0xddaa The problem is a game that called sokoban. lol After we pass the 0 ~ 5 levels, we will enter a menu and choose the game mode. The menu looks like: 1. Go to random infinite challenge mode 2. Go to next stage Next, we opened ida pro and reverse the binary. We can easily see the code like: Then we traced how the return value assigned...... It seems impossible to arrive get_flag(). XD But our goal is very clear, control the EIP and go to get_flag(). We inadvently found the game sometimes g

Documented artifact:
if (playgame() == 1)
    get_flag();
puts(s);
return;

**Expected:** return value assigned.

### analysis: Write-up (command 2)

by 0xddaa The problem is a game that called sokoban. lol After we pass the 0 ~ 5 levels, we will enter a menu and choose the game mode. The menu looks like: 1. Go to random infinite challenge mode 2. Go to next stage Next, we opened ida pro and reverse the binary. We can easily see the code like: Then we traced how the return value assigned...... It seems impossible to arrive get_flag(). XD But our goal is very clear, control the EIP and go to get_flag(). We inadvently found the game sometimes g

Documented artifact:
// just pseudo code
if (win)
  passed++;
return (passed == 228) ? 2 : 0;

**Expected:** return value assigned.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `codegate-ctf-2015/pwnable/sokoban/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/pwnable/sokoban/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
