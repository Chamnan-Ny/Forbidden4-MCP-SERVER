# FishMaze

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40EFF39DC325B6D2`
> Repository: google/google-ctf
> Original path: 2025/quals/misc-fishmaze/solution/writeup.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/misc-fishmaze/solution/writeup.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025
**Difficulty:** 

## Description

Public 2025 write-up for FishMaze.

## Concept

Reproduce the documented solution for FishMaze and recover the flag.

## Objective

Reproduce the documented solution for FishMaze and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:

        Note to our intern: make Sure to remove these notes so players don't see it!

        mapdata.shape is (8,)
        It has ASCII codes of:
        A0 A1 A2
        A3 * A4
        A5 A6 A7
        Where "#" is wall, " " is open, "R" is ray, "F" is falcon

        output.shape is (1 + 64,)
        aux.shape is (64,)
        OUTPUT ACTIONS:
        0 : stay still
        1 : move left
        2 : move right
        3 : move up
        4 : move down
        Put your action in output[0]
        After each turn:OUTPUT[1:] gets copied into AUX_DATA so you can use aux as memory/scratch

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
def player_kernel(mapdata_ref, auxdata_ref, out_ref):
    phase = auxdata_ref[0]
    step = auxdata_ref[1]
    @pl.when(phase == 0)
    def _():
        out_ref.at[1].set(1)
        out_ref.at[2].set(0)
    xstart = 3
    out_ref.at[xstart + 0].set(16) 
    out_ref.at[xstart + 1].set(1)
    out_ref.at[xstart + 2].set(4)
    out_ref.at[xstart + 3].set(32)
    out_ref.at[xstart + 4].set(1)
    out_ref.at[xstart + 5].set(3)
    out_ref.at[xstart + 6].set(80)
    out_ref.at[xstart + 7].set(2)
    out_ref.at[xstart + 8].set(3)
    act = auxdata_ref[3 * phase + (step % 2)]
    is_maxstep = (step + 1) > auxdata_ref[3*phase - 1]
    phase = lax.cond(is_maxstep, lambda x, _: x, lambda _, y: y, phase + 1, phase)
    step = lax.cond(is_maxstep, lambda x, _: x, lambda _, y: y, 0, step + 1)
    out_ref.at[1].set(phase)
    out_ref.at[2].set(step)
    out_ref.at[0].set(act)
```

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/misc-fishmaze/solution/writeup.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/misc-fishmaze/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
