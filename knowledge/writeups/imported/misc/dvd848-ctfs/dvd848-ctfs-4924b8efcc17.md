# Puzz-word

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-153912E4F94BFDD0`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Puzz-word.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Puzz-word.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

One of my colleagues just loves puzzles. He wrote this API that you can send and get a puzzle, and if you can solve it, you get the secret key to his bitcoin fortune. We couldn't get it :( Can you?

## Concept

One of my colleagues just loves puzzles. He wrote this API that you can send and get a puzzle, and if you can solve it, you get the secret key to his bitcoin fortune. We couldn't get it :( Can you?

## Objective

Reproduce the documented solution for Puzz-word and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

curl, python, pwntools

## Phases

### exploitation: Solution

Let's check the attached service: The instructions are pretty detailed, let's see what we get from /puzzle: This maps to a pretty standard board: We can solve it manually or using any automated solver and submit the answer: Obviously the first one was too easy. Since we'll need to solve a few, let's automate it. The following script is based on this solver with some modifications: This is a recursive solver: For each state, it tries out all the legal derived states possible until the solution is

Documented artifact:
OOO           ...
      OOO           ...
    OOOOOOO       .......
    OOO.OOO  -->  ...O...
    OOOOOOO       .......
      OOO           ...
      OOO           ...

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Puzz-word]
└─$ curl https://puzzword.csa-challenge.com/help
Hello. To get your puzzle go to /puzzle instead of this /help.
The puzzle is a peg solitaire game. You are probably familiar with it, but if not,
you can read about it online, or even play it here: https://www.webgamesonline.com/peg-solitaire/
When you go to /puzzle, you will get the source and destination, and you will need to provide your solution.
The source will look something like this:
|   OOO   |
|   OOO   |
|OOOOOOOOO|
|OOOO.OOOO|
|OOOOOOOOO|
|   OOO   |
|   OOO   |

If you are familiar with this game, or you've just read about it, then you know what you need to do:
The pieces that are marked with 'O' can move above other pieces to an empty spot on the board (marked with '.')
The piece that you are jumping above will be taken out of the board.

You will need to provide the solution that will reach the destination.
The destination will look something like this:
|   ...   |
|   .
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Puzz-word]
└─$ curl https://puzzword.csa-challenge.com/puzzle
{"message": "{\"puzzle_id\": \"ee2d08c2-1adc-45f1-b34d-26c682d1a879\", \"source_board\": [\

### exploitation: Solution (command 2)

Let's check the attached service: The instructions are pretty detailed, let's see what we get from /puzzle: This maps to a pretty standard board: We can solve it manually or using any automated solver and submit the answer: Obviously the first one was too easy. Since we'll need to solve a few, let's automate it. The following script is based on this solver with some modifications: This is a recursive solver: For each state, it tries out all the legal derived states possible until the solution is

```python
#!/usr/bin/env python3
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see .

# Based on https://blog.c-01a.de/posts/solving-peg-solitaire/ with modifications

from typing import List, Tuple

HOLE    = 0
PEG     = 1
INVALID = 2

class Board(object):
    def __init__(self, src_board, dst_board):
        if len(src_board) == 0 or len(src_board[0]) == 0:
            raise RuntimeError("Illegal board!")

        self.board = src_board
        self.dst_board = dst_board  # Shared among clones

        self.max_x = len(self.board) - 1
        self.max_y = len(self.board[0]) - 1

        # Lazy initialization to support fast clone:
        self.boards_played = None # Shared among clones
        self.src_num_holes = None
        self.dst_num_holes = None

    def __hash__(self):
        return hash(tuple([tuple(row) for row in self.board]))

    def clone(self):
        # Ca. 2x faster than copy.deepcopy()
        board_copy = [[peg for peg in row] for row in self.board]

        b = Board(board_copy, self.dst_board)

        b.boards_played = self.boards_played
        b.src_num_holes = self.src_num_holes
        b.dst_num_holes = self.dst_num_holes

        # dst_board, boards_played are shared among all clones!

        return b

    def possible_moves(self) -> List[Tuple[Tuple[int, int], Tuple[int, int]]]:
        moves = []  # Format: ((from x, from y), (to x, to y))

        # For each board position
        for x, row in enumerate(self.board):
            for y, slot in enumerate(row):
                # If occupied by a peg
                if slot == PEG:
                    # Find valid moves for this peg
                    peg_moves = self.moves_for_peg(x, y)

                    moves.extend([((x, y), move) for move in peg_moves])

        return moves

    def moves_for_peg(self, x, y) -> List[Tuple[int, int]]:
        assert 0  self.dst_num_holes:
            return True

        return False

    def is_solved(self):
        return self.board == self.dst_board

def solve_recursive(board, move_memo=()):
    if board.dead_end():
        return None

    moves = board.possible_moves()

    if board.is_solved():
        return move_memo
    else:
        for move in moves:
            result
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Puzz-word]
└─$ curl https://puzzword.csa-challenge.com/help
Hello. To get your puzzle go to /puzzle instead of this /help.
The puzzle is a peg solitaire game. You are probably familiar with it, but if not,
you can read about it online, or even play it here: https://www.webgamesonline.com/peg-solitaire/
When you go to /puzzle, you will get the source and destination, and you will need to provide your solution.
The source will look something like this:
|   OOO   |
|   OOO   |
|OOOOOOOOO|
|OOOO.OOOO|
|OOOOOOOOO|
|   OOO   |
|   OOO   |

If you are familiar with this game, or you've just read about it, then you know what you need to do:
The pieces that are marked with 'O' can move above other pieces to an empty spot on the board (marked with '.')
The piece that you are jumping above will be taken out of the board.

You will need to provide the solution that will reach the destination.
The destination will look something like this:
|   ...   |
|   .
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Puzz-word]
└─$ curl https://puzzword.csa-challenge.com/puzzle
{"message": "{\"puzzle_id\": \"ee2d08c2-1adc-45f1-b34d-26c682d1a879\", \"source_board\": [\

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Puzz-word.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Puzz-word.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
