# coding clockwork gurdian

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93990EA77D8FF80A`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_clockwork_gurdian/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_clockwork_gurdian/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

The Clockwork Guardian 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Concept

The Clockwork Guardian 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris Difficulty: Easy Classification: Official

## Objective

Reproduce the documented solution for coding clockwork gurdian and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic programming in Python.
- Understanding Breadth-First Search (BFS) algorithm.
- Familiarity with grid traversal and obstacle handling.

## Tools

python

## Phases

### analysis: Synopsis

Write a program to compute the shortest safe path in a grid-based labyrinth Eldoria's Skywatch Spire from the starting position (0, 0) to the exit cell (denoted by 'E'). The grid is composed of: Safe cells: represented by 0 Hostile sentinels (obstacles): represented by 1 Exit cell: represented by 'E' Movement is restricted to the four cardinal directions (up, down, left, right). If no safe path exists, the program should output -1. For example, given the grid: the expected output is 8 (the minim

**Expected:** [
    [0, 0, 1, 0, 0, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 'E']
]

### analysis: Code Implementation

Below is the Python code with improved, meaningful variable names and detailed inline comments:

```py
from collections import deque

def find_shortest_path(labyrinth):
    # Validate the labyrinth grid and starting cell.
    if not labyrinth or labyrinth[0][0] == 1:
        return -1

    num_rows = len(labyrinth)
    num_cols = len(labyrinth[0])
    
    # Initialize the BFS queue: each element is (row, col, steps_taken)
    bfs_queue = deque([(0, 0, 0)])
    visited_cells = {(0, 0)}
    
    # Define movement directions: right, down, left, up.
    movement_directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while bfs_queue:
        current_row, current_col, steps_taken = bfs_queue.popleft()
        
        # Check if the exit is reached.
        if labyrinth[current_row][current_col] == 'E':
            return steps_taken
        
        # Explore neighboring cells.
        for delta_row, delta_col in movement_directions:
            neighbor_row = current_row + delta_row
            neighbor_col = current_col + delta_col
            
            # Ensure the neighbor is within bounds and not yet visited.
            if (0 <= neighbor_row < num_rows and 
                0 <= neighbor_col < num_cols and 
                (neighbor_row, neighbor_col) not in visited_cells):
                
                # Only consider safe cells or the exit.
                if labyrinth[neighbor_row][neighbor_col] == 0 or labyrinth[neighbor_row][neighbor_col] == 'E':
                    visited_cells.add((neighbor_row, neighbor_col))
                    bfs_queue.append((neighbor_row, neighbor_col, steps_taken + 1))
    
    # Return -1 if no safe path to the exit exists.
    return -1

input_grid = input()

print(find_shortest_path(eval(input_grid)))
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_clockwork_gurdian/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_clockwork_gurdian/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
