# maze

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12EB91582E8B4AAE`
> Repository: shellfarmer/ctf-writeups
> Original path: tamuctf2018/maze/solution.md
> Source: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/maze/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Tamuctf 2018
**Difficulty:** 

## Description

I created this really cool CTF challenge where users are supposed to bypass client side authentication to get a flag. However it seems like people are able get the flag through other means! Can you find and fix the problem in my challenge for me? Local file include allows flag file to be read. Added a check if the path includes flag then it will return index instead. Changes:

## Concept

I created this really cool CTF challenge where users are supposed to bypass client side authentication to get a flag. However it seems like people are able get the flag through other means! Can you find and fix the problem in my challenge for me? Local file include allows flag file to be read. Added a check if the path includes flag then it will return index instead. Changes:

## Objective

Reproduce the documented solution for maze and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- maze
- maze (command 2)

## Tools

file

## Phases

### analysis: maze

I created this really cool CTF challenge where users are supposed to bypass client side authentication to get a flag. However it seems like people are able get the flag through other means! Can you find and fix the problem in my challenge for me? Local file include allows flag file to be read. Added a check if the path includes flag then it will return index instead. Changes:

Documented artifact:
33 -    if (filePath == __dirname)
33 +	if (filePath == __dirname || filePath.indexOf('flag'))

**Expected:** return index instead.

### analysis: maze (command 2)

I created this really cool CTF challenge where users are supposed to bypass client side authentication to get a flag. However it seems like people are able get the flag through other means! Can you find and fix the problem in my challenge for me? Local file include allows flag file to be read. Added a check if the path includes flag then it will return index instead. Changes:

Documented artifact:
Service Check Succeeded After Attack
flag: <REDACTED_FLAG>

**Expected:** return index instead.

## Source

- Repository: `shellfarmer/ctf-writeups`
- Path: `tamuctf2018/maze/solution.md`
- Commit: `935386f059a37b853669793cc52f68ffcbe3fe97`
- URL: https://github.com/shellfarmer/ctf-writeups/blob/935386f059a37b853669793cc52f68ffcbe3fe97/tamuctf2018/maze/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
