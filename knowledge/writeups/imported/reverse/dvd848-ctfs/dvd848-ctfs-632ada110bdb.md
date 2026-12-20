# First Person (Part III)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83D0D8DDA97DF21C`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/First_Person_Part_III.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/First_Person_Part_III.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

Sometimes you need a bird's eye view to see everything the world has to offer. Same game attachment as part I and II

## Concept

Sometimes you need a bird's eye view to see everything the world has to offer. Same game attachment as part I and II

## Objective

Reproduce the documented solution for First Person (Part III) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

So, we need to fly. This probably means to somehow change the player's attributes. We'll need to dump them first. To dump them, we'll create override.cfg with the following content: This will load script.gd on startup, so we create it with the following content: If we start the executable from the command line, we get the following dump: Notice how one of the attributes is gravity. We can set it to 0 by calling set("gravity", 0). It's even possible to add that line to our previous try_unlock so

```text
extends Node

func _ready():
	print("User Script Running!")
	var root = get_parent()
	var original: Node = preload("res://Player.gd").new()
	var script = original.get_script()
	if script:
		print(script.get_script_method_list())
		print(original.get_property_list())
```

**Expected:** [autoload]
custom_script="res://script.gd"
...
User Script Running!
[{ "name": "_ready", "args": [], "default_args": [], "flags": 1, "id": 0, "return": { "name": "", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 6 } }, { "name": "add_this", "args": [{ "name": "string", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 131072 }, { "name": "key", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 131072 }], "default_args": [], "flags": 1, "id": 0, "return": { "name": "", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 131072 } }, { "name": "_unhandled_input", "args": [{ "name": "event", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 131072 }], "default_args": [], "flags": 1, "id": 0, "return": { "name": "", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 6 } }, { "name": "_physics_process", "args": [{ "name": "delta", "class_name": &"", "type": 0, "hint": 0, "hint_string": "", "usage": 131072 }], "default_args":

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/First_Person_Part_III.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/First_Person_Part_III.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
