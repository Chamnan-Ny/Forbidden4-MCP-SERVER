# CTF Misc - Games, VMs & Constraint Solving (Part 3) - 15-Puzzle Solvability as Bit Encoder (SharifCTF 8)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04C097A751B79278`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#15-puzzle-solvability-as-bit-encoder-sharifctf-8
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

128 15-puzzles encode 128 bits of a flag. Each bit is 1 if the puzzle is solvable, 0 if not:

## Concept

Apply the documented 15-Puzzle Solvability as Bit Encoder (SharifCTF 8) technique when a challenge shows the same pattern.

## Objective

Apply the documented 15-Puzzle Solvability as Bit Encoder (SharifCTF 8) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 128 15-puzzles encode 128 bits of a flag. Each bit is 1 if the puzzle is solvable, 0 if not:
- 15-Puzzle Solvability as Bit Encoder (SharifCTF 8)

## Tools

python

## Phases

### analysis: Recognize 15-Puzzle Solvability as Bit Encoder (SharifCTF 8)

128 15-puzzles encode 128 bits of a flag. Each bit is 1 if the puzzle is solvable, 0 if not:

### exploitation: 15-Puzzle Solvability as Bit Encoder (SharifCTF 8)

Apply the documented 15-puzzle solvability as bit encoder (sharifctf 8) technique with challenge-specific parameters and inspect the result.

```python
def is_solvable(grid):
    # Count inversions (pairs where a > b and a appears before b)
    flat = [x for row in grid for x in row if x != 0]
    inversions = sum(1 for i in range(len(flat))
                     for j in range(i+1, len(flat)) if flat[i] > flat[j])
    # For 4x4: solvable iff inversions + blank_row_from_bottom is even
    blank_row = next(i for i, row in enumerate(grid) if 0 in row)
    blank_from_bottom = len(grid) - 1 - blank_row
    return (inversions + blank_from_bottom) % 2 == 0

flag_bits = ''.join('1' if is_solvable(puzzle) else '0' for puzzle in puzzles)
flag = bytes(int(flag_bits[i:i+8], 2) for i in range(0, len(flag_bits), 8))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#15-puzzle-solvability-as-bit-encoder-sharifctf-8

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
