# Objective 5 – Open HID Lock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CC9A6A36DF56067`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2020
> Original path: OBJECTIVE 05 - Open HID Lock.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/OBJECTIVE%2005%20-%20Open%20HID%20Lock.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2020
**Difficulty:** 

## Description

Open the HID lock in the Workshop. Talk to Bushy Evergreen near the talk tracks for hints on this challenge. You may also visit Fitzy Shortstack in the kitchen for tips.

## Concept

Open the HID lock in the Workshop. Talk to Bushy Evergreen near the talk tracks for hints on this challenge. You may also visit Fitzy Shortstack in the kitchen for tips.

## Objective

Reproduce the documented solution for Objective 5 – Open HID Lock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE:
- PROCEDURE: (command 2)
- PROCEDURE: (command 3)

## Phases

### analysis: PROCEDURE:

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi

Documented artifact:
pm3 --> auto

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

### analysis: PROCEDURE: (command 2)

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi

Documented artifact:
pm3 --> lf hid read

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

### analysis: PROCEDURE: (command 3)

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi

Documented artifact:
pm3--> lf hid sim –w H10301 --fc 113 --cn 6025

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2020`
- Path: `OBJECTIVE 05 - Open HID Lock.md`
- Commit: `852cc6862fa2ff05ca75b8c80d0c1854915eb7a1`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2020/blob/852cc6862fa2ff05ca75b8c80d0c1854915eb7a1/OBJECTIVE%2005%20-%20Open%20HID%20Lock.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
