# rev pickle funny

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D54180827BF4784`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: rev/rev-pickle-funny/exploit.py
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-pickle-funny/exploit.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

The constants (K1, K2) were extracted from each of the 70 check blocks in the pickle data. For example, the first check is (char ^ 137) == 253. # Reverse the operation: char = K1 ^ K2

## Concept

The constants (K1, K2) were extracted from each of the 70 check blocks in the pickle data. For example, the first check is (char ^ 137) == 253. # Reverse the operation: char = K1 ^ K2

## Objective

Use the documented rev pickle funny script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- rev pickle funny
- reverse_engineering

## Phases

### analysis: Review the documented script

The constants (K1, K2) were extracted from each of the 70 check blocks in the pickle data. For example, the first check is (char ^ 137) == 253. # Reverse the operation: char = K1 ^ K2

**Expected:** The script's inputs and assumptions match the target.

### exploitation: rev pickle funny

Run the documented rev pickle funny script with challenge-specific values.

```python
# The constants (K1, K2) were extracted from each of the 70 check blocks
# in the pickle data. For example, the first check is (char ^ 137) == 253.
constants = [
    (137, 253), (200, 167), (204, 164), (128, 251), (223, 176), (235, 131),
    (102, 57), (155, 241), (199, 244), (14, 61), (68, 62), (238, 177),
    (16, 127), (137, 225), (52, 107), (170, 199), (144, 164), (76, 34),
    (103, 56), (155, 170), (30, 65), (13, 105), (62, 14), (120, 22),
    (169, 221), (55, 104), (180, 223), (160, 206), (225, 142), (179, 196),
    (240, 175), (148, 230), (9, 56), (209, 178), (104, 3), (215, 136),
    (78, 122), (86, 9), (196, 180), (94, 111), (252, 159), (232, 131),
    (98, 14), (182, 133), (10, 85), (128, 246), (147, 254), (88, 7),
    (28, 41), (242, 193), (185, 138), (173, 192), (29, 40), (165, 250),
    (23, 123), (220, 237), (221, 182), (16, 35), (46, 113), (6, 50),
    (19, 76), (79, 45), (192, 244), (90, 62), (221, 130), (78, 127),
    (87, 51), (229, 214), (10, 62), (189, 192)
]

flag = ""
for k1, k2 in constants:
    # Reverse the operation: char = K1 ^ K2
    flag += chr(k1 ^ k2)

print(flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `rev/rev-pickle-funny/exploit.py`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-pickle-funny/exploit.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
