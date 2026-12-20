# deadalus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFA6BF792C6ECC00`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Prog/deadalus/deadalus.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/deadalus/deadalus.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Deadalus has lost the technical information of his famous maze and is left with a few old blueprints. He want's to add some improvements to it but got lost along the way. If you could just help him count the number of unique loops in different parts of the maze, it would be... amazing ? The maze is magic, so there is no notion of walls and corridors, but there are gateways that allow you to travel in a direction (L: left, R: right, U: up, D: down). Some gateways are special, and allow you to go in two opposit directions (-: left/right, |: up/down). If a gateway leads to another part of the maze (-> it leads outside of the grid), the loop is not complete, so don't count it. The same loop can't go twice through the same special getaway to go in both directions, it automatically leads to two different loops. In the previsous example, there are two unique loops. There are detailed on the fol

## Concept

Deadalus has lost the technical information of his famous maze and is left with a few old blueprints. He want's to add some improvements to it but got lost along the way. If you could just help him count the number of unique loops in different parts of the maze, it would be... amazing ? The maze is magic, so there is no notion of walls and corridors, but there are gateways that allow you to travel in a direction (L: left, R: right, U: up, D: down). Some gateways are special, and allow you to go in two opposit directions (-: left/right, |: up/down). If a gateway leads to another part of the maze (-> it leads outside of the grid), the loop is not complete, so don't count it. The same loop can't go twice through the same special getaway to go in both directions, it automatically leads to two different loops. In the previsous example, there are two unique loops. There are detailed on the fol

## Objective

Reproduce the documented solution for deadalus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
. R . D . .
R . . . . D
. | . L . .
. . . . . .
. R . U . .

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
. ----- . .   . . . . . .   . . . . . .
. | . | . .   . . . . . .   -----------
. ----- . .   . ----- . .   . . . . . |
. . . . . .   . | . | . .   . . . . . |
. . . . . .   . ----- . .   . . . . . |

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
. . . . . .   . . . ^ . .  |  . . . . . .   . . . . . .
. . . . . .   . . . | . .  |  . . . . . .   . . . . . .
. R . | . .   . ->. | . .  |  . R . - . .   . ->. X . .
. . . . . .   . . . | . .  |  . . . . . .   . . . . . .
. . . . . .   . . . v . .  |  . . . . . .   . . . . . .

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Prog/deadalus/deadalus.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/deadalus/deadalus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
