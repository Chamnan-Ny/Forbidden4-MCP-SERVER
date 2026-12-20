# CHALLENGES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B42C2D6A38690518`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2019
> Original path: CHALLENGES.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/CHALLENGES.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2019
**Difficulty:** 

## Description

Challenge 1 - Mongo Pilfer Challenge Challenge 2 - Escape Ed Challenge 3 - Nyanshell Challenge 4 - Frosty Keypad Challenge 5 - Graylog Challege 6 - IOT Braces Challenge 7 - Linux Path Challenge 8 - Xmas Cheer Laser Challenge 9 - Holiday Hack Trail

## Concept

Challenge 1 - Mongo Pilfer Challenge Challenge 2 - Escape Ed Challenge 3 - Nyanshell Challenge 4 - Frosty Keypad Challenge 5 - Graylog Challege 6 - IOT Braces Challenge 7 - Linux Path Challenge 8 - Xmas Cheer Laser Challenge 9 - Holiday Hack Trail

## Objective

Reproduce the documented solution for CHALLENGES and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE:
- PROCEDURE: (command 2)
- PROCEDURE: (command 3)

## Tools

file, john

## Phases

### analysis: PROCEDURE:

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’

Documented artifact:
> Get-Content /home/callingcard.txt

**Expected:** output more readable.

### analysis: PROCEDURE: (command 2)

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’

Documented artifact:
> Get-History

**Expected:** output more readable.

### analysis: PROCEDURE: (command 3)

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’

Documented artifact:
> Get-ChildItem Env: | Format-List

**Expected:** output more readable.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2019`
- Path: `CHALLENGES.md`
- Commit: `7188fcab17504fa1804109801817989afc90a542`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/CHALLENGES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
