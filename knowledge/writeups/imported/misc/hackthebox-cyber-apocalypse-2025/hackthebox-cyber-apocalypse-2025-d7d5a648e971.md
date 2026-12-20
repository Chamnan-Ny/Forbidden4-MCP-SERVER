# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49074E24A85C18B4`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_dragon_fury/htb/solver.py
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_fury/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Read the first line: a string representing a list of subarrays. Read the second line: the target total damage. Convert the input string to a Python list and parse the target as an integer. Iterate over every possible combination: one element from each subarray. Prepare the output text.

## Concept

Read the first line: a string representing a list of subarrays. Read the second line: the target total damage. Convert the input string to a Python list and parse the target as an integer. Iterate over every possible combination: one element from each subarray. Prepare the output text.

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Read the first line: a string representing a list of subarrays. Read the second line: the target total damage. Convert the input string to a Python list and parse the target as an integer. Iterate over every possible combination: one element from each subarray. Prepare the output text.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import ast
from itertools import product

# Read the first line: a string representing a list of subarrays.
input_arr = input().strip()  # For example: "[[13, 15, 27, 17], [24, 15, 28, 6, 15, 16], [7, 25, 10, 14, 11], [23, 30, 14, 10]]"
# Read the second line: the target total damage.
total_str = input().strip()  # For example: "77"

# Convert the input string to a Python list and parse the target as an integer.
arrays = ast.literal_eval(input_arr)
target = int(total_str)

# Iterate over every possible combination: one element from each subarray.
solution = None
for combo in product(*arrays):
    if sum(combo) == target:
        solution = list(combo)
        break

# Prepare the output text.
if solution is not None:
    input_text = str(solution)
else:
    input_text = "No valid combination found"

print(input_text)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_dragon_fury/htb/solver.py`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_fury/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
