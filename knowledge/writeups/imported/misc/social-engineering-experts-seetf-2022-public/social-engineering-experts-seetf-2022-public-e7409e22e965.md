# solve min

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF72DFCA4DBC5BA7`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: misc/To-Infinity/solve/solve-min.py
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/misc/To-Infinity/solve/solve-min.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

408 moves moves = "------------------------------------------/-/-/--------/-/---/-/----/--------/-/----/--/-/---/-/----------------/-/---/-----/--/-/----/----/-/-/-/-/-/--/-/---/---/-/-/-/-/-/-/-/-/----/--/-/--/-/-/-/-/-/--/-/--------------------/----/--/---/---/-----/----/--/--/--------/-----/-/---/-----/------/-/----/---/-/--/-------/----/-/-------------/-/--/-/-/-/--/-/--------/-/-/-/-/-/---/-/---/---/-----/-/--/--/-/--/" 390 moves

## Concept

408 moves moves = "------------------------------------------/-/-/--------/-/---/-/----/--------/-/----/--/-/---/-/----------------/-/---/-----/--/-/----/----/-/-/-/-/-/--/-/---/---/-/-/-/-/-/-/-/-/----/--/-/--/-/-/-/-/-/--/-/--------------------/----/--/---/---/-----/----/--/--/--------/-----/-/---/-----/------/-/----/---/-/--/-------/----/-/-------------/-/--/-/-/-/--/-/--------/-/-/-/-/-/---/-/---/---/-----/-/--/--/-/--/" 390 moves

## Objective

Use the documented solve min script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve min
- miscellaneous

## Phases

### analysis: Review the documented script

408 moves moves = "------------------------------------------/-/-/--------/-/---/-/----/--------/-/----/--/-/---/-/----------------/-/---/-----/--/-/----/----/-/-/-/-/-/--/-/---/---/-/-/-/-/-/-/-/-/----/--/-/--/-/-/-/-/-/--/-/--------------------/----/--/---/---/-----/----/--/--/--------/-----/-/---/-----/------/-/----/---/-/--/-------/----/-/-------------/-/--/-/-/-/--/-/--------/-/-/-/-/-/---/-/---/---/-----/-/--/--/-/--/" 390 moves

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve min

Run the documented solve min script with challenge-specific values.

```python
import requests

# 408 moves
# moves = "------------------------------------------/-/-/--------/-/---/-/----/--------/-/----/--/-/---/-/----------------/-/---/-----/--/-/----/----/-/-/-/-/-/--/-/---/---/-/-/-/-/-/-/-/-/----/--/-/--/-/-/-/-/-/--/-/--------------------/----/--/---/---/-----/----/--/--/--------/-----/-/---/-----/------/-/----/---/-/--/-------/----/-/-------------/-/--/-/-/-/--/-/--------/-/-/-/-/-/---/-/---/---/-----/-/--/--/-/--/"

# 390 moves
moves = "-----/---/--/----/+++/-/-----------/-/-/-/--/-/----/--/-/-/---/-/-----/----/-/-/-/-/--/---------/-/-/-/-/------/----/--/----------------------/----/-----/-/---/-/-/---/-/-----/-------/--/-/-/-/-/--/---/-/--/---/--/-----/-/---/-/-/----/-/------/----/---/-/----/---/------------/-/-/----/-/-/-/-----/---/------/--/--/-/--/-------/-/----/----------/-/-/-/----/-----------------/---------/----/"

requests.post("http://{target_ip}:20002/api/submit", 
    json = {
        "player_name": "Jules!!",
        "moves": moves
    }
)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `misc/To-Infinity/solve/solve-min.py`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/misc/To-Infinity/solve/solve-min.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
