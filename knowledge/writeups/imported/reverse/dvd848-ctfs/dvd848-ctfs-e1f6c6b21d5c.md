# First Person (Part II)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DE03A7A49753AFF`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/First_Person_Part_II.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/First_Person_Part_II.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

Escape the walls of simulation, get the next flag. Same game attachment as Part I

## Concept

Escape the walls of simulation, get the next flag. Same game attachment as Part I

## Objective

Reproduce the documented solution for First Person (Part II) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

We need to somehow escape the arena. There's a gate to the arena, and when we approach it we are prompted to enter a password. We don't know the password, of course, but above it there's a very useful sign: This must be the implementation for the password comparison. While the important part is redacted, it does give us a very big push in the right direction. Searching for some keywords found in the script leads us to this GitHub issue, which might have inspired the code. If we could just overwr

```text
extends "res://Player.gd"

func try_unlock(a):
	var script = GDScript.new()
	script.source_code = "func cmp():\n\treturn 1==1"
	script.reload()
	var script_instance = script.new()
	return script_instance.call("cmp")
```

**Expected:** [remap]
path="res://player_override.gd"

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/First_Person_Part_II.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/First_Person_Part_II.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
