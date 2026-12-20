# Hack.lu CTF 2014: At Gunpoint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8732F175210E55CD`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/at-gunpoint/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/at-gunpoint/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

So it appears to be a Gameboy game. When running it in an emulator, an image of a cowboy is shown. After some time the screen changes and you are requested to input a correct sequence to get the key. There are multiple ways of solving this issue. For example, you can extract the sprites from the ROM and puzzle them back together. There’s an easier solution, however. From a programming point of view, it would be logical if the game would call a specific function when the right input was given. So why not just try calling all of those functions at the beginning of the file? Using bgb you can easily manipulate the instruction pointer and jump all over the code. Simply select a line and press F6

## Concept

So it appears to be a Gameboy game. When running it in an emulator, an image of a cowboy is shown. After some time the screen changes and you are requested to input a correct sequence to get the key. There are multiple ways of solving this issue. For example, you can extract the sprites from the ROM and puzzle them back together. There’s an easier solution, however. From a programming point of view, it would be logical if the game would call a specific function when the right input was given. So why not just try calling all of those functions at the beginning of the file? Using bgb you can easily manipulate the instruction pointer and jump all over the code. Simply select a line and press F6

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: At Gunpoint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, radare2

## Phases

### analysis: Write-up

So it appears to be a Gameboy game. When running it in an emulator, an image of a cowboy is shown. After some time the screen changes and you are requested to input a correct sequence to get the key. There are multiple ways of solving this issue. For example, you can extract the sprites from the ROM and puzzle them back together. There’s an easier solution, however. From a programming point of view, it would be logical if the game would call a specific function when the right input was given. So

```bash
file gunpoint_2daf5fe3fb236b398ff9e5705a058a7f.dat
gunpoint_2daf5fe3fb236b398ff9e5705a058a7f.dat: Gameboy ROM: "FLUX", [ROM ONLY], ROM: 256Kbit
```

**Expected:** shown.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/at-gunpoint/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/at-gunpoint/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
