# Antwarz PVE - Medium

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-848E6705A1E3D493`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Prog/antwarz2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Prog/antwarz2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

In this challenges, you will to code your own bot, that will control an ant colony. In the two first challenges (easy and medium), you will compete against my bots. If you succeed, you will enter the PVP arena, to compete against other players. 10min before the CTF's end, scoring will stop, and the team with the most points will be awarded a flag worth 10 points. It might not be much, but it could mean the different between a second or first place ;) Find out more about the game in the documentation section of the dedicated plateform! It's worth noting that the goal of the challenges is not to exploit the plateform, but to create the best bot possible. Anyone finding a security failure is welcome to report it, but any challenge solved through such a vulnerability would be rendered void. You can find the source code of the game engine with the first challenge of the series, would you want

## Concept

In this challenges, you will to code your own bot, that will control an ant colony. In the two first challenges (easy and medium), you will compete against my bots. If you succeed, you will enter the PVP arena, to compete against other players. 10min before the CTF's end, scoring will stop, and the team with the most points will be awarded a flag worth 10 points. It might not be much, but it could mean the different between a second or first place ;) Find out more about the game in the documentation section of the dedicated plateform! It's worth noting that the goal of the challenges is not to exploit the plateform, but to create the best bot possible. Anyone finding a security failure is welcome to report it, but any challenge solved through such a vulnerability would be rendered void. You can find the source code of the game engine with the first challenge of the series, would you want

## Objective

Reproduce the documented solution for Antwarz PVE - Medium and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Tools

netcat

## Phases

### analysis: Write Up

The medium bot is a bit more complexe : It has a searcher ant, that recons the grid to find a new sugar cube Once a sugar cube is located, the colonny will empty it, following a circular route, to avoid blocking one another While emptying the cube, they are carefull not to step on ANY ant One strategy to beat it, is to use the strategy used by the medium bot : while you have your own strategy to collect cubes, you should send one ant on the path of the ennemy colonny collect path to stop them if

**Expected:** INCOMING

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Prog/antwarz2/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Prog/antwarz2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
