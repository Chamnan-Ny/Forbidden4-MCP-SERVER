# cub

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2A4564C9E8C00C3`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Prog/cub/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/cub/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

This is a very simple puzzle. The pieces are in the puzzle.pickle file in the following format: up, right, down, left are the IDs of the piece edges. You should put together corresponding edges. There are no unused pieces. They are all integers. The payload field is a python string, composed of a single character contained in the following charset '0123456789abcdef'. The flag is the concatenation of the payloads of the pieces composing the diagonal from the upper-left corner to the lower-right corner. Format : <REDACTED_FLAG> Author : Log_s

## Concept

This is a very simple puzzle. The pieces are in the puzzle.pickle file in the following format: up, right, down, left are the IDs of the piece edges. You should put together corresponding edges. There are no unused pieces. They are all integers. The payload field is a python string, composed of a single character contained in the following charset '0123456789abcdef'. The flag is the concatenation of the payloads of the pieces composing the diagonal from the upper-left corner to the lower-right corner. Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for cub and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, file

## Phases

### analysis: Write up

This challenge can be solved only by using basic list and loop handleling. The idea here is to find a corner first. The upper-left corner is the piece that has up and left identifiers that doesn't have a twin. A simple nested loop will do the trick. Then, we simply have to iterate over the pieces, and find the piece to it's right (wich's left id corresponds to the current piece's right id), and so on. When hitting the end of the line, just get the piece bollow. The size of each line can be found

```python
import time
import pickle
import math

start_time = time.time()

INPUT_FILE = "puzzle.pickle"
UP = 0
RIGHT = 1
DOWN = 2
LEFT = 3
PAYLOAD = 4

# Parse input
puzzle_pieces = pickle.loads(open(INPUT_FILE, "rb").read())
SIZE = int(math.sqrt(len(puzzle_pieces)))
print(f"[+] Puzzle size: {SIZE}x{SIZE} ({len(puzzle_pieces)} pieces)")

# Find upper left corner
upper_left = None
for piece1 in puzzle_pieces:
    found = True
    for piece2 in puzzle_pieces:
        if piece1[UP] == piece2[DOWN] or piece1[LEFT] == piece2[RIGHT]:
            found = False
            break
    if found:
        upper_left = piece1
        break
puzzle_pieces.remove(upper_left)
print(f"[+] Found upper left corner: {upper_left}")

# Reconstruct puzzle
puzzle = [[None for _ in range(SIZE)] for __ in range(SIZE)]
puzzle[0][0] = upper_left
x, y = 1, 0
while len(puzzle_pieces) > 0:
    if x == 0:
        for piece in puzzle_pieces:
            if piece[UP] == puzzle[y-1][0][DOWN]:
                puzzle[y][x] = piece
                puzzle_pieces.remove(piece)
                break
    else:
        for piece in puzzle_pieces:
            if piece[LEFT] == puzzle[y][x-1][RIGHT]:
                puzzle[y][x] = piece
                puzzle_pieces.remove(piece)
                break
    x += 1
    if x == SIZE:
        x = 0
        y += 1

# Read flag
flag = ""
for i in range(SIZE):
    flag += puzzle[i][i][4]
print(f"[+] Flag : <REDACTED_FLAG>}}")

print(f"\n--- {time.time() - start_time} seconds ---")
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Prog/cub/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/cub/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
