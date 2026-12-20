# 01 Lizard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72E89764831BA05B`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 24/files/01 - Lizard/solve.py
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2024/files/01%20-%20Lizard/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

!/usr/bin/env python3 # Not a typo. They're double base64 encoded.

## Concept

!/usr/bin/env python3 # Not a typo. They're double base64 encoded.

## Objective

Use the documented 01 Lizard script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- 01 Lizard
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # Not a typo. They're double base64 encoded.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: 01 Lizard

Run the documented 01 Lizard script with challenge-specific values.

```python
#!/usr/bin/env python3
import base64

def main():
    segments = [
        "Wm14aFozczNOak0wTWpZNVlXVmhPRGs9",
        "WXpBME16UmtOVGt3TWpnPQ==",
        "TWpVeU9UWXlORGN3ZlE9PQ=="
    ]

    flag = ""

    for item in segments:
        # Not a typo. They're double base64 encoded.
        item = base64.b64decode(item)
        item = base64.b64decode(item)
        flag += item.decode()

    print(flag)
    
if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 24/files/01 - Lizard/solve.py`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2024/files/01%20-%20Lizard/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
