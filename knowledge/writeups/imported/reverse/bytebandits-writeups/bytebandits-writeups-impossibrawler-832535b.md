# Impossibrawler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE7823CFD2FFF0BA`
> Repository: ByteBandits/writeups
> Original path: csaw-quals-2023/rev/Impossibrawler/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2023/rev/Impossibrawler/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CSAW Quals 2023
**Difficulty:** 

## Description

Public csaw quals 2023 write-up for Impossibrawler.

## Concept

Reproduce the documented solution for Impossibrawler and recover the flag.

## Objective

Reproduce the documented solution for Impossibrawler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```js
extends Node2D

var totalenemies = 0
var rng = RandomNumberGenerator.new()
var enemies_left = 0

func _process(delta):
    var mousepos = get_global_mouse_position()
    get_node("Crosshair").position = mousepos

    if enemies_left == 0:
        rng.seed = int(Vals.sd)
        var fbytes = rng.randf()
        Vals.sd = fbytes
        fbytes = str(fbytes)
        var flg = fbytes.to_ascii().hex_encode()
        $CanvasLayer / Label.set_text("<REDACTED_FLAG>")

func _on_Enemy_killed():
    enemies_left -= 1

func _on_Enemy_alive():
    totalenemies += 1
    enemies_left += 1

func _ready():

    Input.set_mouse_mode(Input.MOUSE_MODE_HIDDEN)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```js
extends Node2D

var totalenemies = 0
var rng = RandomNumberGenerator.new()
var enemies_left = 0

func _process(delta):
    var mousepos = get_global_mouse_position()
    get_node("Crosshair").position = mousepos

    if enemies_left == 0:
        rng.seed = Vals.hits ^ enemies_left ^ Vals.playerdmg
        var fbytes = rng.randf()
        Vals.sd = fbytes
        get_tree().change_scene("res://Scenes/Level_2.tscn")

func _on_Enemy_killed():
    enemies_left -= 1

func _on_Enemy_alive():
    totalenemies += 1
    enemies_left += 1

func _ready():

    Input.set_mouse_mode(Input.MOUSE_MODE_HIDDEN)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```js
extends Node

var rng = RandomNumberGenerator.new()

func _ready():
    rng.seed = 0
    var fbytes1 = str(rng.randf())
    var flg = fbytes1.to_ascii().hex_encode()
    print("<REDACTED_FLAG>")
    pass
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-quals-2023/rev/Impossibrawler/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2023/rev/Impossibrawler/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
