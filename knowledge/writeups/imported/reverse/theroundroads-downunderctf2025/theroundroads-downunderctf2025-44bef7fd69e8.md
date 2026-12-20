# rev/godot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-327A6992E0DE19BE`
> Repository: TheRoundRoads/DownUnderCTF2025
> Original path: rev/godot/solve.md
> Source: https://github.com/TheRoundRoads/DownUnderCTF2025/blob/09e11e28e90a2a8eea78863e5e995dd7c60c9409/rev/godot/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DownUnderCTF 2025
**Difficulty:** 

## Description

Attempting to open the pck gives an error, saying an encryption key is needed. This encryption key is 64 characters long representing 32 bytes. Since the executable needs to decrypt the pck file, the encryption key must be stored in the executable somewhere. Watching this video https://www.youtube.com/watch?v=fWjuFmYGoSY gives us an idea of how to find the encryption key. The file is so big, it took extremely long to open in ida. I did this by looking for the string: 'fae.is_null()'. This gives us the entire string: 'Condition "fae.is_null()" is true. Returning: false' Then we have to look after that to see where the executable writes the encryption key from memory. In the decompilation afte

## Concept

Attempting to open the pck gives an error, saying an encryption key is needed. This encryption key is 64 characters long representing 32 bytes. Since the executable needs to decrypt the pck file, the encryption key must be stored in the executable somewhere. Watching this video https://www.youtube.com/watch?v=fWjuFmYGoSY gives us an idea of how to find the encryption key. The file is so big, it took extremely long to open in ida. I did this by looking for the string: 'fae.is_null()'. This gives us the entire string: 'Condition "fae.is_null()" is true. Returning: false' Then we have to look after that to see where the executable writes the encryption key from memory. In the decompilation afte

## Objective

Reproduce the documented solution for rev/godot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 2: Decompiling the godot code
- Part 2: Decompiling the godot code (command 2)

## Tools

file

## Phases

### analysis: Part 2: Decompiling the godot code

Using the encryption key, we can get the source code for the project. After looking at the dialogue files in .godot, there doesn't seem to be anything interesting. So we want to look at player.gd. In particular, the line if lucky and godot: seems suspicious as it moves the player to some weird location. We can patch that to if true to execute once we interact with the shop. To do this, we can use the command line: Then rename the new file with the original filename. After playing the game and in

```text
extends CharacterBody2D

const SPEED = 200.0
const JUMP_VELOCITY = -400.0

@onready var playerSprite = $AnimatedSprite2D
@onready var isAlive = true
@onready var lucky = false
@onready var godot = false
@onready var pozzo = false
@onready var shop = false

func _physics_process(delta: float) -> void:
	if isAlive:
		if Input.is_action_pressed("interact") and is_on_floor():
			if shop:
				if lucky and godot:
					global_position.x = 0
					global_position.y = -10000
				elif godot:
					DialogueManager.show_example_dialogue_balloon(load("res://dialgoue/estragon_godot.dialogue"), "start")
				else:
					DialogueManager.show_example_dialogue_balloon(load("res://dialgoue/estragon.dialogue"), "start")
				
			elif pozzo:
				DialogueManager.show_example_dialogue_balloon(load("res://dialgoue/pozzo.dialogue"), "start")
				lucky = true
		
		if Input.is_action_pressed("jump") and is_on_floor():
			velocity.y = JUMP_VELOCITY
		elif Input.is_action_pressed("move_left"):
			playerSprite.flip_h = true
			velocity.x = -1 * SPEED
			if is_on_floor():
				playerSprite.animation = "move"
		elif Input.is_action_pressed("move_right"):
			playerSprite.flip_h = false
			velocity.x = SPEED
			if is_on_floor():
				playerSprite.animation = "move"
		else:
			velocity.x = 0
			if is_on_floor():
				playerSprite.animation = "idle" 
		
		# Gravity + fall anim
		if not is_on_floor():
			playerSprite.animation = "air"
			velocity += get_gravity() * delta
			
	else:
		playerSprite.animation = "death"
		velocity.x = 0
		
	move_and_slide()
```

### analysis: Part 2: Decompiling the godot code (command 2)

Using the encryption key, we can get the source code for the project. After looking at the dialogue files in .godot, there doesn't seem to be anything interesting. So we want to look at player.gd. In particular, the line if lucky and godot: seems suspicious as it moves the player to some weird location. We can patch that to if true to execute once we interact with the shop. To do this, we can use the command line: Then rename the new file with the original filename. After playing the game and in

Documented artifact:
gdre_tools.exe --pck-patch=ductf_2025_godot_encrypted.pck --patch-file=player.gd=res://src/player.gd --output=ductf_2025_godot_encrypted_patched.pck --key=52d066de1115fc479e53fcf821715ad7db73e12df7e557833712136b4ff7529e

## Source

- Repository: `TheRoundRoads/DownUnderCTF2025`
- Path: `rev/godot/solve.md`
- Commit: `09e11e28e90a2a8eea78863e5e995dd7c60c9409`
- URL: https://github.com/TheRoundRoads/DownUnderCTF2025/blob/09e11e28e90a2a8eea78863e5e995dd7c60c9409/rev/godot/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
