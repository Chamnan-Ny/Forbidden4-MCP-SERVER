# Welcome Game - K.L.M

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-435863611A765B5D`
> Repository: BreizhCTF/breizhctf-2025
> Original path: blockchain/welcome-game/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/welcome-game/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

On remarque qu'il effectue plusieurs checks lorsque nous appelons la fonction "submitSolution()" après quelques vérifications on comprend que c'est un sudoku. On sort donc notre meilleur solver en ligne et on récupère la solution. Win ! On récupère ensuite notre flag sur la plateforme.

## Concept

On remarque qu'il effectue plusieurs checks lorsque nous appelons la fonction "submitSolution()" après quelques vérifications on comprend que c'est un sudoku. On sort donc notre meilleur solver en ligne et on récupère la solution. Win ! On récupère ensuite notre flag sur la plateforme.

## Objective

Reproduce the documented solution for Welcome Game - K.L.M and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Contrat
- Solve

## Phases

### analysis: Contrat

On a ici un contrat avec une grille :

**Expected:** constructor() {
        solved = false;
        initialGrid = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ];
    }

### exploitation: Solve

On remarque qu'il effectue plusieurs checks lorsque nous appelons la fonction "submitSolution()" après quelques vérifications on comprend que c'est un sudoku. On sort donc notre meilleur solver en ligne et on récupère la solution. Win ! On récupère ensuite notre flag sur la plateforme.

```bash
~ cast send $TARGET "submitSolution(uint8[9][9])" '[[5,3,4,6,7,8,9,1,2],[6,7,2,1,9,5,3,4,8],[1,9,8,3,4,2,5,6,7],[8,5,9,7,6,1,4,2,3],[4,2,6,8,5,3,7,9,1],[7,1,3,9,2,4,8,5,6],[9,6,1,5,3,7,2,8,4],[2,8,7,4,1,9,6,3,5],[3,4,5,2,8,6,1,7,9]]' -r $RPC --private-key $PK

~ cast call $TARGET "solved()(bool)" -r $RPC
true
```

**Expected:** [
    [5,3,4,6,7,8,9,1,2],
    [6,7,2,1,9,5,3,4,8],
    [1,9,8,3,4,2,5,6,7],
    [8,5,9,7,6,1,4,2,3],
    [4,2,6,8,5,3,7,9,1],
    [7,1,3,9,2,4,8,5,6],
    [9,6,1,5,3,7,2,8,4],
    [2,8,7,4,1,9,6,3,5],
    [3,4,5,2,8,6,1,7,9]
    ]

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `blockchain/welcome-game/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/welcome-game/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
