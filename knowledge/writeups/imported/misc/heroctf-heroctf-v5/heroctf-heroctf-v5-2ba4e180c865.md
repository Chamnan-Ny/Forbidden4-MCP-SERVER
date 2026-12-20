# zzle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2A0056E7F7A8FC7`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Prog/zzle/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/zzle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

It's the same type of puzzle as before, but much larger. The pieces are in the puzzle.pickle file in the following format: The small difference with the previous puzzle is that the flag is only composed of every third piece's payload on the diagonal. For example, if the concatenated payloads of the diagonal form the string 'abcdef', then the flag is Hero{ace} The input file being quite large, I would advise to test your optimisations on the previous puzzle file. The file is available here : https://mega.nz/file/6Fo1iSSC#ZNiCrbrleGI_3sWyUaLVM3fVWHDgP49vxkDvbM3WfYA (password: <REDACTED_SECRET> And here : https://drive.google.com/file/d/1v2vsAf8PbcjySHRqRJV6r24D5tv9XPDt/view?usp=sharing (same password) Format : <REDACTED_FLAG> Author : Log_s

## Concept

It's the same type of puzzle as before, but much larger. The pieces are in the puzzle.pickle file in the following format: The small difference with the previous puzzle is that the flag is only composed of every third piece's payload on the diagonal. For example, if the concatenated payloads of the diagonal form the string 'abcdef', then the flag is Hero{ace} The input file being quite large, I would advise to test your optimisations on the previous puzzle file. The file is available here : https://mega.nz/file/6Fo1iSSC#ZNiCrbrleGI_3sWyUaLVM3fVWHDgP49vxkDvbM3WfYA (password: <REDACTED_SECRET> And here : https://drive.google.com/file/d/1v2vsAf8PbcjySHRqRJV6r24D5tv9XPDt/view?usp=sharing (same password) Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for zzle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, file

## Phases

### analysis: Write up

With a puzzle this big, you have to apply some optimisation methods. First question: what needs optimizing ? In other words: what is so slow that it makes this challenge impossible to solve using the previous methods ? Well two things, that are linked. First is finding the upper-front-left corner. The nested loop as shown before is bound to fail. This puzzle is made of 2 097 152 pieces. The nested loop loops 4 398 046 511 104 times in the worst case. It goes without saying that our computer can'

```python
lefts = {}
for piece in puzzle_pieces:
    lefts[piece[LEFT]] = piece
```

**Expected:** shown before is bound to fail.

### analysis: Write up (command 2)

With a puzzle this big, you have to apply some optimisation methods. First question: what needs optimizing ? In other words: what is so slow that it makes this challenge impossible to solve using the previous methods ? Well two things, that are linked. First is finding the upper-front-left corner. The nested loop as shown before is bound to fail. This puzzle is made of 2 097 152 pieces. The nested loop loops 4 398 046 511 104 times in the worst case. It goes without saying that our computer can'

```python
# We want to find the neighbor directly to the right of the piece p
neighbour = lefts[p[RIGHT]]
```

**Expected:** shown before is bound to fail.

### analysis: Write up (command 3)

With a puzzle this big, you have to apply some optimisation methods. First question: what needs optimizing ? In other words: what is so slow that it makes this challenge impossible to solve using the previous methods ? Well two things, that are linked. First is finding the upper-front-left corner. The nested loop as shown before is bound to fail. This puzzle is made of 2 097 152 pieces. The nested loop loops 4 398 046 511 104 times in the worst case. It goes without saying that our computer can'

```python
uniq_ups = list(set(ups.keys()) - set(downs.keys()))
```

**Expected:** shown before is bound to fail.

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Prog/zzle/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/zzle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
