# Command Keen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4686CE574A813152`
> Repository: Dvd848/CTFs
> Original path: 2020_CheckPoint_CSA/Command_Keen.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/Command_Keen.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2020 CheckPoint CSA
**Difficulty:** 

## Description

.' \ \ \ \ . / \ \ \ \ '. /\ | | | | \ \ | | | | \ / _|||| \ / / \ | / | ' | _| | | (|) | /\ | | ' ' | \ / ] ' '\ \_/ .| ' ',' \_.' |_/ \ ,. ,. /\ \ . || \ . ----\ \ / / ' ---/ | ._ /| \/ / -,./ | ' / / | | ('._|_| By Geoff Sims © 1998 Welcome to the land of CSA! In this challenge you'll help our CSA hero KEEN to find the lost secret :) Your first mission is to find the secret sentence - spread in the game levels. To complete the mission you'll use the attached game code, and game recordings that would guide you to the secret sentence. Each recording file stores information of KEEN's movements in the game, according to the following format: 2Bytes - movement counter 2Bytes - 2 buttons click - for throwing/jumping as in the game controller settings 2Bytes - x direction of movement 2Bytes - y direction of movement . . In order to find out what is the secret sentence you should be able to p

## Concept

.' \ \ \ \ . / \ \ \ \ '. /\ | | | | \ \ | | | | \ / _|||| \ / / \ | / | ' | _| | | (|) | /\ | | ' ' | \ / ] ' '\ \_/ .| ' ',' \_.' |_/ \ ,. ,. /\ \ . || \ . ----\ \ / / ' ---/ | ._ /| \/ / -,./ | ' / / | | ('._|_| By Geoff Sims © 1998 Welcome to the land of CSA! In this challenge you'll help our CSA hero KEEN to find the lost secret :) Your first mission is to find the secret sentence - spread in the game levels. To complete the mission you'll use the attached game code, and game recordings that would guide you to the secret sentence. Each recording file stores information of KEEN's movements in the game, according to the following format: 2Bytes - movement counter 2Bytes - 2 buttons click - for throwing/jumping as in the game controller settings 2Bytes - x direction of movement 2Bytes - y direction of movement . . In order to find out what is the secret sentence you should be able to p

## Objective

Reproduce the documented solution for Command Keen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

Let's take a look at the zip file contents: It looks like an Open Source release of the 90s computer game "Commander Keen in Keen Dreams", just like the previous challenge. We can use this information to find the original release and diff it against the copy we received. We find the following significant differences: The hints are replacing level names and seem interesting. We actually saw these changes in the previous challenge too, but didn't use them. We can compile the game according to the

```bash
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# ls
README.txt  Recordings  Source
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# ls Recordings/
10.BIN  11.BIN  12.BIN  13.BIN  14.BIN  15.BIN  16.BIN  1.BIN  2.BIN  3.BIN  4.BIN  5.BIN  6.BIN  7.BIN  8.BIN  9.BIN
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# ls Source/
audiokdr.h    id_asm.equ  id_in.h      id_rf.h      id_us.h       id_vw.c    kd_act2.c  kd_play.c    lzhuff.h   soft.h
gelib.c       id_ca.c     id_mm.c      id_sd.c      id_us_s.c     id_vw.h    kd_def.h   kdreams.prj  lzw.h      static
gelib.h       id_ca.h     id_mm.h      id_sd.h      id_vw_a.asm   jam_io.c   kd_demo.c  LICENSE      README.md
graphkdr.equ  id_heads.h  id_rf_a.asm  id_us_a.asm  id_vw_ac.asm  jam_io.h   kd_keen.c  lscr         sl_file.h
graphkdr.h    id_in.c     id_rf.c      id_us.c      id_vw_ae.asm  kd_act1.c  kd_main.c  lzhuf.c      soft.c
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# cat Source/README.md | head
# Commander Keen in Keen Dreams

This repository contains the source for Commander Keen in Keen Dreams.  It is released under the GNU GPLv2+.  See LICENSE for more details.

The release of the source code does not affect the licensing of the game data files, which you must still legally acquire.  This includes the static data included in this repository for your convenience.  However, you are permitted to link and distribute that data for the purposes of compatibility with the original game.

This release was made possible by a crowdfunding effort.  It is brought to you by Javier M. Chavez and Chuck Naaden with additional support from:

* Dave Allen
* Kirill Illenseer
```

**Expected:** we see: We then arrive to the level map, from which we are able to visit the different levels.

### exploitation: Solution (command 2)

Let's take a look at the zip file contents: It looks like an Open Source release of the 90s computer game "Commander Keen in Keen Dreams", just like the previous challenge. We can use this information to find the original release and diff it against the copy we received. We find the following significant differences: The hints are replacing level names and seem interesting. We actually saw these changes in the previous challenge too, but didn't use them. We can compile the game according to the

```bash
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# diff Source/kd_play.c ../../Stateful_Keen/keen-master/kd_play.c --side-by-side --suppress-common-lines
"The Land of CSA",                                            | "The Land of Tuberia",
"CSA HINT: I",                                                | "Horseradish Hill",
"CSA HINT: o",                                                | "The Melon Mines",
"CSA HINT: A",                                                | "Bridge Bottoms",
"CSA HINT: 8",                                                | "Rhubarb Rapids",
"CSA HINT: e",                                                | "Parsnip Pass",
"CSA HINT: 7",                                                | "Spud City",
"CSA HINT: h",                                                | "Apple Acres",
"CSA HINT: R",                                                | "Grape Grove",
"CSA HINT: c",                                                | "Brussels Sprout Bay",
"CSA HINT: !",                                                | "Squash Swamp",
"CSA HINT: L",                                                | "Boobus' Chamber",
"CSA HINT: _",                                                | "Castle Tuberia",
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen# diff Source/kd_demo.c ../../Stateful_Keen/keen-master/kd_demo.c --side-by-side --suppress-common-lines
        US_CenterWindow (40,3);                               |         US_CenterWindow (16,3);
        US_PrintCentered("Game Over! No flag for you!");      |         US_PrintCentered("Game Over!");
        US_CenterWindow(40,7);                                |         US_CenterWindow(22,7);
        US_CPrint("Status Window - the flag isn't here (      |         US_CPrint("Status Window");
```

**Expected:** we see: We then arrive to the level map, from which we are able to visit the different levels.

### exploitation: Solution (command 3)

Let's take a look at the zip file contents: It looks like an Open Source release of the 90s computer game "Commander Keen in Keen Dreams", just like the previous challenge. We can use this information to find the original release and diff it against the copy we received. We find the following significant differences: The hints are replacing level names and seem interesting. We actually saw these changes in the previous challenge too, but didn't use them. We can compile the game according to the

```bash
root@kali:/media/sf_CTFs/checkpoint/Command_Keen/command-keen/Recordings# xxd -g 2 -c 8 -e 1.BIN | head
00000000: 0005 0000 0000 0000  ........
00000008: 0002 0000 ff81 0000  ........
00000010: 0010 0000 ff81 ff81  ........
00000018: 0003 0000 ff81 0000  ........
00000020: 0001 0000 0000 0000  ........
00000028: 0004 0000 007f 007f  ........
00000030: 0002 0000 0000 007f  ........
00000038: 0002 0000 ff81 0000  ........
00000040: 0001 0000 ff81 007f  ........
00000048: 0003 0000 007f 007f  ........
```

**Expected:** we see: We then arrive to the level map, from which we are able to visit the different levels.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_CheckPoint_CSA/Command_Keen.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/Command_Keen.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
