# solve expert

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA0BD8D78AE5BAFD`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Jemmy/零知识数独/solve_expert.py
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/零知识数独/solve_expert.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Checks whether it will be legal to assign num to the given row, col # Check if we find the same num # in the similar row , we # return false # Check if we find the same num in # the similar column , we # return false # Check if we find the same num in # the particular 3*3 matrix, # we return false

## Concept

Checks whether it will be legal to assign num to the given row, col # Check if we find the same num # in the similar row , we # return false # Check if we find the same num in # the similar column , we # return false # Check if we find the same num in # the particular 3*3 matrix, # we return false

## Objective

Use the documented solve impossible script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve expert
- miscellaneous
- solve impossible

## Phases

### analysis: Review the documented script

Checks whether it will be legal to assign num to the given row, col # Check if we find the same num # in the similar row , we # return false # Check if we find the same num in # the similar column , we # return false # Check if we find the same num in # the particular 3*3 matrix, # we return false

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve expert

Run the documented solve expert script with challenge-specific values.

```python
import json
from os import system

N = 9
# Checks whether it will be
# legal to assign num to the
# given row, col
def isSafe(grid, row, col, num):
  
    # Check if we find the same num
    # in the similar row , we
    # return false
    for x in range(9):
        if grid[row][x] == num:
            return False

    # Check if we find the same num in
    # the similar column , we
    # return false
    for x in range(9):
        if grid[x][col] == num:
            return False

    # Check if we find the same num in
    # the particular 3*3 matrix,
    # we return false
    startRow = row - row % 3
    startCol = col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[i + startRow][j + startCol] == num:
                return False
    return True

# Takes a partially filled-in grid and attempts
# to assign values to all unassigned locations in
# such a way to meet the requirements for
# Sudoku solution (non-duplication across rows,
# columns, and boxes) */
def solveSudoku(grid, row, col):
  
    # Check if we have reached the 8th
    # row and 9th column (0
    # indexed matrix) , we are
    # returning true to avoid
    # further backtracking
    if (row == N - 1 and col == N):
        return True
      
    # Check if column value  becomes 9 ,
    # we move to next row and
    # column start from 0
    if col == N:
        row += 1
        col = 0

    # Check if the current position of
    # the grid already contains
    # value >0, we iterate for next column
    if grid[row][col] > 0:
        return solveSudoku(grid, row, col + 1)
    for num in range(1, N + 1, 1):
      
        # Check if it is safe to place
        # the num (1-9)  in the
        # given row ,col  ->we
        # move to next column
        if isSafe(grid, row, col, num):
          
            # Assigning the num in
            # the current (row,col)
            # position of the grid
            # and assuming our assigned
            # num in the position
            # is correct
            grid[row][col] = num

            # Checking for next possibility with next
            # column
            if solveSudoku(grid, row, col + 1):
                return True

        # Removing the assigned num ,
        # since our assumption
        # was wrong , and we go for
        # next assumption with
        # diff num value
        grid[row][col] = 0
    return False

# Driver Code

puzzle = [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 9, 0, 0, 0, 0, 7, 0, 0, 0, 0, 4, 6, 1, 0, 5, 0, 0, 0, 2, 0, 0, 0, 1, 3, 0, 6, 0, 0, 0, 0, 9, 4, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 2, 0, 0, 0, 1, 9, 0, 2, 0, 7, 0, 0]

unsolved_grid = [puzzle[i:i+9] for i in range(0, 81, 9)]
solved_grid = [puzzle[i:i+9] for i in range(0, 81, 9)]
solveSudoku(solved_grid, 0, 0)

print(unsolved_grid)
print(solved_grid)
data = {'unsolved_grid': unsolved_grid, 'solved_grid': solved_grid}
with open('input.json', 'w') as f:
    json.dump(data, f)

print('input.json created')

system('snarkjs calculatewitness sudoku.wasm input.json')

system('snarkjs proof sudoku.zkey witness.wtns proof.json public.json')

system('snarkjs groth16 verify verification_key.json public.json proof.json')
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: solve impossible

Run the documented solve impossible script with challenge-specific values.

```python
import json
from os import system

N = 9
# Checks whether it will be
# legal to assign num to the
# given row, col

def isSafe(grid, row, col, num):

    # Check if we find the same num
    # in the similar row , we
    # return false
    for x in range(9):
        if grid[row][x] == num:
            return False

    # Check if we find the same num in
    # the similar column , we
    # return false
    for x in range(9):
        if grid[x][col] == num:
            return False

    # Check if we find the same num in
    # the particular 3*3 matrix,
    # we return false
    startRow = row - row % 3
    startCol = col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[i + startRow][j + startCol] == num:
                return False
    return True

# Takes a partially filled-in grid and attempts
# to assign values to all unassigned locations in
# such a way to meet the requirements for
# Sudoku solution (non-duplication across rows,
# columns, and boxes) */

def solveSudoku(grid, row, col):

    # Check if we have reached the 8th
    # row and 9th column (0
    # indexed matrix) , we are
    # returning true to avoid
    # further backtracking
    if (row == N - 1 and col == N):
        return True

    # Check if column value  becomes 9 ,
    # we move to next row and
    # column start from 0
    if col == N:
        row += 1
        col = 0

    # Check if the current position of
    # the grid already contains
    # value >0, we iterate for next column
    if grid[row][col] > 0:
        return solveSudoku(grid, row, col + 1)
    for num in [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8, 9]:

        # Check if it is safe to place
        # the num (1-9)  in the
        # given row ,col  ->we
        # move to next column
        if isSafe(grid, row, col, num):

            # Assigning the num in
            # the current (row,col)
            # position of the grid
            # and assuming our assigned
            # num in the position
            # is correct
            grid[row][col] = num

            # Checking for next possibility with next
            # column
            if solveSudoku(grid, row, col + 1):
                return True

        # Removing the assigned num ,
        # since our assumption
        # was wrong , and we go for
        # next assumption with
        # diff num value
        grid[row][col] = 0
    return False

# Driver Code

puzzle = [9, 0, 0, 0, 0, 0, 1, 0, 0, 
          8, 0, 0, 0, 0, 0, 2, 0, 0,
          7, 0, 0, 0, 0, 0, 3, 0, 0,
          0, 0, 1, 0, 0, 0, 0, 0, 6,
          0, 2, 0, 0, 0, 0, 0, 7, 0,
          0, 0, 3, 0, 0, 0, 0, 0, 0,
          0, 1, 0, 0, 0, 0, 0, 6, 0,
          0, 0, 2, 0, 0, 0, 0, 0, 7,
          0, 3, 0, 0, 0, 0, 0, 0, 0]

unsolved_grid = [puzzle[i:i+9] for i in range(0, 81, 9)]

# puzzle = [puzzle[i] if puzzle[i] != 0 else -1 for i in range(81)]
solved_grid = [puzzle[i:i+9] for i in range(0, 81, 9)]
solveSudoku(solved_grid, 0, 0)

print(unsolved_grid)
print(solved_grid)
data = {'unsolved_grid': unsolved_grid, 'solved_grid': solved_grid}
with open('input.json', 'w') as f:
    json.dump(data, f)

print('input.json created')

system('snarkjs calculatewitness sudoku_hack.wasm input.json')

system('snarkjs proof sudoku.zkey witness.wtns proof.json public.json')

system('snarkjs groth16 verify verification_key.json public.json proof.json')
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Jemmy/零知识数独/solve_expert.py`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/零知识数独/solve_expert.py
- Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Jemmy/零知识数独/solve_impossible.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
