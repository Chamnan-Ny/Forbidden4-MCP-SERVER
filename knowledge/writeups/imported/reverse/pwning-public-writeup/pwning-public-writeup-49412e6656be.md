# re180 0ldskoo1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F88D6EDE441E438`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/re180-0ldskoo1/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re180-0ldskoo1/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

This challenge is an Xbox iso. You run it via the xqemu xbox emulator, and it plays a 3D animation of the flag. However, most of the flag is obscured by a giant red rectangle that occasionally appears across the screen. Also: I just noticed that the author of the emulator is also the author of this challenge. No wonder xqemu plays so nice with IDA. <3

## Concept

This challenge is an Xbox iso. You run it via the xqemu xbox emulator, and it plays a 3D animation of the flag. However, most of the flag is obscured by a giant red rectangle that occasionally appears across the screen. Also: I just noticed that the author of the emulator is also the author of this challenge. No wonder xqemu plays so nice with IDA. <3

## Objective

Reproduce the documented solution for re180 0ldskoo1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gdb

## Phases

### exploitation: Solution

To solve the challenge, I first used the extract-xiso tool to get a binary that IDA could load. xqemu preserves qemu's remote gdb support, so a normal IDA debugging setup works great here. Akin to most game-console reversing challenges, the Xbox binary contains a bunch of library code and it's not immediately obvious where the real challenge starts. In effort to find the application code relevant to this CTF challenge, I attempted to find the program's "main loop" by stepping through execution i

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/re180-0ldskoo1/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re180-0ldskoo1/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
