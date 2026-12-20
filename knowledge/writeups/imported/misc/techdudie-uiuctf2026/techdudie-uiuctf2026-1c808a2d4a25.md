# solve movement

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-527BF8E206EA55D9`
> Repository: TechDudie/uiuctf2026
> Original path: MovementI/solve_movement.py
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/MovementI/solve_movement.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

# Use only the carrier melody notes (the regular duration-75 notes).

## Concept

# Use only the carrier melody notes (the regular duration-75 notes).

## Objective

Use the documented solve movement script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve movement
- miscellaneous

## Phases

### analysis: Review the documented script

# Use only the carrier melody notes (the regular duration-75 notes).

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve movement

Run the documented solve movement script with challenge-specific values.

```python
from __future__ import annotations

from analyze_movement import build

def main() -> None:
    _, _, _, _, segments, _ = build(structural=True)

    # Use only the carrier melody notes (the regular duration-75 notes).
    normal_notes = [note for segment in segments for note in segment["norms"]]
    intervals = [
        abs(normal_notes[i + 1]["note"] - normal_notes[i]["note"])
        for i in range(len(normal_notes) - 1)
    ]

    marker = (6, 3, 5, 2, 4)
    hit_positions = [
        i
        for i in range(len(intervals) - len(marker))
        if tuple(intervals[i : i + len(marker)]) == marker
    ]

    hidden = "".join(chr(intervals[i + len(marker)] + 64) for i in hit_positions)
    print(f"marker hits: {len(hit_positions)}")
    print(f"hidden text: {hidden}")
    print(f"candidate flag: <REDACTED_FLAG>")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `MovementI/solve_movement.py`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/MovementI/solve_movement.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
