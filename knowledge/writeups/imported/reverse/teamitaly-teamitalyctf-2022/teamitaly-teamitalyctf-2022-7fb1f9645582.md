# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0915E5C12649211E`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: CrackmeEVA/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/CrackmeEVA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

This challenge consists of an emulator and a program to be emulated. The goal of the challenge is to find the activation code that satisfies the emulated program. The two programs (ik1vm and crackme_eva) cooperate and make the reverser life hard via antidebugging tricks, self-modifying code and exploitation of buffer overflows. The flow of the challenge can be better understood by looking at the commented source codes.

## Concept

This challenge consists of an emulator and a program to be emulated. The goal of the challenge is to find the activation code that satisfies the emulated program. The two programs (ik1vm and crackme_eva) cooperate and make the reverser life hard via antidebugging tricks, self-modifying code and exploitation of buffer overflows. The flow of the challenge can be better understood by looking at the commented source codes.

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gdb

## Phases

### exploitation: Solution

There are several ways to solve the challenge. Most of the tricks in the challs require the rev.eng. to understand what is going on. The emulator starts and patches its own handler of the division by 0, by making it call an antidebugging routine. crackme_eva loads the flag in memory, sets up the data tape and performs a division by 0. The antidebugging routine gets triggered. If it's the first time that it gets called, it unpacks and then executes (otherwise it skips the unpacking routine). It c

**Expected:** output that the format is wrong (with an actual check) or that the flag is incorrect.

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `CrackmeEVA/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/CrackmeEVA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
