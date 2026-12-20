# coding dragon fury

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CF6A9EEA28D6520`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: coding/coding_dragon_fury/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_fury/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Dragon Fury 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris, xclow3n Difficulty: Easy Classification: Official

## Concept

Dragon Fury 18th March 2025 Prepared By: xclow3n Challenge Author(s): makelaris, xclow3n Difficulty: Easy Classification: Official

## Objective

In the epic battle against Malakar's dark forces, the ancient dragons must unleash a series of precise attacks. Each round of battle offers several potential damage values, but only one unique combination of these attacks will sum up exactly to the damage required to vanquish the enemy. Your Task: Input Processing: Read a single string that represents a list of subarrays. Each subarray contains possible damage values for one round of attack. _Example:_ [[13, 15, 27, 17], [24, 15, 28, 6, 15, 16], [7, 25, 10, 14, 11], [23, 30, 14, 10]] Target Damage: Read an integer T representing the target total damage required to defeat the enemy. Determine the Correct Attack Combination: Pick exactly one d

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Input Format Explanation
- Code Walkthrough

## Tools

python

## Phases

### analysis: Input Format Explanation

1. First Input Line: A single string representing a list of subarrays. Each subarray corresponds to a round of attack and contains several possible damage values. 2. Second Input Line: An integer T that represents the target total damage required. Example Input:

**Expected:** [[13, 15, 27, 17], [24, 15, 28, 6, 15, 16], [7, 25, 10, 14, 11], [23, 30, 14, 10]]
77

### exploitation: Code Walkthrough

Below is the complete solution code:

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
    output_text = str(solution)
else:
    output_text = "No valid combination found"

print(output_text)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `coding/coding_dragon_fury/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/coding/coding_dragon_fury/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
