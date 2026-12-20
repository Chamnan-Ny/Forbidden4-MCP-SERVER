# 1989

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56D0EA73FD42F683`
> Repository: Dvd848/CTFs
> Original path: 2023_GoogleCTF_BQ/1989.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1989.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 GoogleCTF BQ
**Difficulty:** 

## Description

The Game Boy is an 8-bit, handheld game console from Nintendo that was released in 1989. It has a 160x144 pixel monochrome LCD screen, two buttons on the left side (A and B) and a directional pad in the center. There is also a power button on top and an audio jack on the bottom. Games are stored on cartridges that are inserted into the top of the console.

## Concept

The Game Boy is an 8-bit, handheld game console from Nintendo that was released in 1989. It has a 160x144 pixel monochrome LCD screen, two buttons on the left side (A and B) and a directional pad in the center. There is also a power button on top and an audio jack on the bottom. Games are stored on cartridges that are inserted into the top of the console.

## Objective

Reproduce the documented solution for 1989 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 1
- Challenge 1 (command 2)

## Phases

### analysis: Challenge 1

We have finally infiltrated into a mainframe. You need to get the dot to the other corner. Unfortunately, the path is riddled with mines. But I figure a Hacker like you can find a way around it? FLAG FORMAT: "FLAG example" Again, we got a GameBoy game. It was composed of a small figure located in the top-left corner of the screen, which apparently needs to make it to the bottom right corner of the screen without stepping on an invisible mine. For this challenge we'll need more than just inspecti

```asm
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c4d (cy: 753540) ppu:+0 |[00]0x2c4d: 18 00     jr +0          
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c4f (cy: 753552) ppu:+0 |[00]0x2c4f: 18 00     jr +0          
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c51 (cy: 753564) ppu:+0 |[00]0x2c51: 18 00     jr +0          
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c53 (cy: 753576) ppu:+0 |[00]0x2c53: 18 00     jr +0          
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c55 (cy: 753588) ppu:+0 |[00]0x2c55: 18 00     jr +0          
A:63 F:---- BC:3300 DE:0063 HL:dff5 SP:dfec PC:2c57 (cy: 753600) ppu:+0 |[00]0x2c57: 05        dec b          
A:63 F:-N-- BC:3200 DE:0063 HL:dff5 SP:dfec PC:2c58 (cy: 753604) ppu:+0 |[00]0x2c58: c2 4d 2c  jp nz,$2c4d
```

### analysis: Challenge 1 (command 2)

We have finally infiltrated into a mainframe. You need to get the dot to the other corner. Unfortunately, the path is riddled with mines. But I figure a Hacker like you can find a way around it? FLAG FORMAT: "FLAG example" Again, we got a GameBoy game. It was composed of a small figure located in the top-left corner of the screen, which apparently needs to make it to the bottom right corner of the screen without stepping on an invisible mine. For this challenge we'll need more than just inspecti

```bash
cut -c 97- < trace3_end.log | sort | uniq -c | sort -n | grep " 1 " | grep call
      1 call $0200
      1 call $0592
      1 call $1470
      1 call $147f
      1 call $1498
      1 call $14ac
      1 call $14cf
      1 call $1531
      1 call $1572
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_GoogleCTF_BQ/1989.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1989.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
