# Ph0wn CTF: Don't Panic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67146ADFD2CBF49B`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/retro/dont-panic-300/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/retro/dont-panic-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

In this patched Infocom Interactive Fiction, you will wake up with a splitting headache for the worst day of your life, as the Earth is going to be demolished by a fleet of Ph0wn Constructor spaceships... However, you will have several options in order to grab the Ph0wn flag, either enjoy this classic game and/or enter the Matrix that hides behind it... To score, please remove all spaces in the flag you find. sha256: DONTPANIC b3e036978cd71523b0a2a8e5592a42334eaaae202fa0471e5e5b5f586209270d Author: raspberry4all

## Concept

In this patched Infocom Interactive Fiction, you will wake up with a splitting headache for the worst day of your life, as the Earth is going to be demolished by a fleet of Ph0wn Constructor spaceships... However, you will have several options in order to grab the Ph0wn flag, either enjoy this classic game and/or enter the Matrix that hides behind it... To score, please remove all spaces in the flag you find. sha256: DONTPANIC b3e036978cd71523b0a2a8e5592a42334eaaae202fa0471e5e5b5f586209270d Author: raspberry4all

## Objective

Reproduce the documented solution for Ph0wn CTF: Don't Panic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Playing the game
- Decoding the flag

## Tools

strings, file

## Phases

### analysis: Playing the game

The game is a (hacked) version of the *Hitchhiker's guide to the Galaxy*. I played the game a little, for fun, and got ran over by a bulldozer several times ;) I finally decided it was time to work out a solution for the challenge ;P and read walk through to work my way out. Read this if you want to solve the challenge, don't read these if you want to play the game: walkthrough #1 walkthrough #2 There are 5 major steps: 1. In your house, you need to get your gown and swallow analgesic to stop yo

Documented artifact:
>type "thou" on keyboard
The glass case opens. Also, the Matrix of the Universe is revealed to you for a fraction of a second. You see the Z-machine that runs it
all, including an hexdump of a Ph0wn flag:       0a85 187b 07c1 28ac 1545 987d

### flag_recovery: Decoding the flag

The hexdump 0a85 187b 07c1 28ac 1545 987d is Z-Machine text that we need to decode. We use the specs for that. In Z-Machine, text is made of 2-byte words, so: 0a 85 18 7b 07 c1 28 ac 15 45 98 7d Each word is divided into three 5-bit 'Z-characters', plus 1 bit left over which marks the end if it is set: 0 00010 10100 00101: 0x02 0x14 0x05 0 00110 00011 11011: 0x06 0x03 0x1b 0 00001 11110 00001 0x01 0x1e 0x01 0 01010 00101 01100: 0x0a 0x05 0x0c 0 00101 01010 00101: 0x05 0x0a 0x05 1 00110 00011 111

```bash
./infodump ./distribute/DONTPANIC

Story file is ./distribute/DONTPANIC

    **** Story file header ****

Z-code version:           5
```

**Expected:** Story file is ../infocom.dat

    **** Abbreviations ****

[ 0] "the "
[ 1] "you "
[ 2] ", "
[ 3] "You "
...
[51] "nothing "
[52] "Ph0wn "

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/retro/dont-panic-300/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/retro/dont-panic-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
