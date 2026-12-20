# Break In 2017 - A dance partner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95A94377FF1F5330`
> Repository: ctfs/write-ups-2017
> Original path: breakin-ctf-2017/misc/A-dance-partner/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/misc/A-dance-partner/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breakin CTF 2017
**Difficulty:** 

## Description

by ironmaniiith When you observe the RGB values or each block in the Jumbo Maze, you find that all the blocks (except the green starting block) have the RGB values of the type (x, x, x). If you observe closely, all such 'x' in the maze are corresponding to the ascii values of 0-9 and a-z. The actual values associated with the blocks can be found here Hence you can obtain a 2d Array based on the ascii values of the maze. Also when you observe the metadata associated with the image, you will find a comment as follows: Now the hint for the above content was given in the question. Animesh learns only the easy steps, which were "forward, backward, right and left". Also the above code is nothing b

## Concept

by ironmaniiith When you observe the RGB values or each block in the Jumbo Maze, you find that all the blocks (except the green starting block) have the RGB values of the type (x, x, x). If you observe closely, all such 'x' in the maze are corresponding to the ascii values of 0-9 and a-z. The actual values associated with the blocks can be found here Hence you can obtain a 2d Array based on the ascii values of the maze. Also when you observe the metadata associated with the image, you will find a comment as follows: Now the hint for the above content was given in the question. Animesh learns only the easy steps, which were "forward, backward, right and left". Also the above code is nothing b

## Objective

Reproduce the documented solution for Break In 2017 - A dance partner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by ironmaniiith When you observe the RGB values or each block in the Jumbo Maze, you find that all the blocks (except the green starting block) have the RGB values of the type (x, x, x). If you observe closely, all such 'x' in the maze are corresponding to the ascii values of 0-9 and a-z. The actual values associated with the blocks can be found here Hence you can obtain a 2d Array based on the ascii values of the maze. Also when you observe the metadata associated with the image, you will find

**Expected:** ^[[A^[[D^[[C^[[A^[[C^[[C^[[B^[[D^[[A^[[A^[[A^[[A^[[D^[[D^[[D^[[C^[[B^[[A^[[B^[[B^[[A^[[C^[[C^[[D^[[C^[[B^[[C^[[D^[[A^[[B^[[A^[[D^[[B^[[C^[[C^[[A^[[B^[[C^[[A^[[D^[[B^[[C^[[C^[[C^[[D^[[D^[[C^[[C^[[B^[[A^[[A^[[C^[[C^[[C^[[D^[[B^[[B^[[C^[[A^[[B^[[A^[[C^[[C^[[C^[[A^[[D^[[D^[[D^[[B^[[A^[[A^[[A^[[D^[[C^[[C^[[C^[[C^[[D^[[A^[[D^[[A^[[D^[[D^[[B^[[C^[[C^[[D^[[B^[[B^[[A^[[A^[[B^[[A^[[A^[[C^[[B^[[A^[[D^[[A^[[D^[[B^[[D^[[D^[[C^[[D^[[D^[[B^[[A^[[D^[[D^[[C^[[A^[[D^[[A^[[C^[[A^[[A^[[B^[[B^[[C^[[A^[[B^[[A^[[D^[[A^[[B^[[C^[[A^[[B^[[D^[[D^[[B^[[C^[[D^[[B^[[A^[[C^[[B^[[B^[[B^[[B^[[D^[[C^[[C^[[C^[[C^[[D^[[B^[[C^[[B^[[B^[[D^[[B^[[A^[[D^[[C^[[A^[[B^[[D^[[D^[[A^[[B^[[D^[[C^[[B^[[B^[[A^[[D^[[A^[[D^[[B^[[C^[[B^[[A^[[D^[[D^[[D^[[B^[[D^[[B^[[C^[[D^[[C^[[D^[[B^[[A^[[A^[[A^[[D^[[C^[[A^[[A^[[C^[[B^[[C^[[C^[[B^[[C^[[C^[[B^[[B^[[A^[[D^[[B^[[C^[[B^[[D^[[D^[[A^[[C^[[D^[[B^[[B^[[B^[[B^[[D^[[D^[[B^[[C^[[B^[[C^[[C^[[B^[[C^[[C^[[C^[[A^[[C^[[C^[[A^[[C^[[C^[[B^[[D^[[C^[[D^[[D^[[D^[[D^[[D^[[B^[[D^[[C^[[C^[[B^[[C^[[D^[[B^[[D^[[C
...
x8xxbzu1btgh6zvz9z9e9ygygtitgtgyotipi3jpi3oio3oihiotdndtrj5j5toos8nn5nrxtxx4f4o7pmkbp7pxrxpxpmp7pmy4kmqmqyjybobwj70c2c04j4jc2cj4jce707j70wb3gxgnmmmc8t1ihioioio3j3i3909zitbzuzbx18x8j8j8a8xwzwv29eo

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `breakin-ctf-2017/misc/A-dance-partner/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/misc/A-dance-partner/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
