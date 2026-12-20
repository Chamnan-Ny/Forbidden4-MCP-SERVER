# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE97FB2C1F82B960`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: reverse-wordle/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/reverse-wordle/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

(answer, first-row emojis) # bit i = 1 if position i is yellow # First remove greens so they don't count toward yellows

## Concept

(answer, first-row emojis) # bit i = 1 if position i is yellow # First remove greens so they don't count toward yellows

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Phases

### analysis: Review the documented script

(answer, first-row emojis) # bit i = 1 if position i is yellow # First remove greens so they don't count toward yellows

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
import urllib.request
from collections import Counter

# (answer, first-row emojis)
GAMES = [
    ("REBUT", "⬛⬛🟨⬛🟨"),
    ("CRASS", "🟨⬛⬛⬛⬛"),
    ("DITTY", "⬛⬛⬛🟨⬛"),
]

WORDLIST_URL = "https://raw.githubusercontent.com/tabatkins/wordle-list/main/words"

def yellow_mask_from_emojis(row: str) -> int:
    # bit i = 1 if position i is yellow
    mask = 0
    for i, ch in enumerate(row.strip()):
        if ch == "🟨":
            mask |= (1  int:
    guess = guess.lower()
    answer = answer.lower()

    # First remove greens so they don't count toward yellows
    remaining = Counter(answer)
    green = [False]*5
    for i in range(5):
        if guess[i] == answer[i]:
            green[i] = True
            remaining[guess[i]] -= 1

    # Now mark yellows using remaining letter counts
    mask = 0
    for i in range(5):
        if green[i]:
            continue
        c = guess[i]
        if remaining[c] > 0:
            mask |= (1  list[str]:
    with urllib.request.urlopen(WORDLIST_URL) as r:
        data = r.read().decode("utf-8", errors="replace")
    return [w.strip().lower() for w in data.split() if len(w.strip()) == 5 and w.strip().isalpha()]

def main():
    targets = [(ans.lower(), yellow_mask_from_emojis(row)) for ans, row in GAMES]
    words = load_words()

    out = []
    for w in words:
        if all(yellow_mask(w, ans) == tgt for ans, tgt in targets):
            out.append(w)

    print(f"{len(out)} candidates:")
    print("\n".join(out))

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `reverse-wordle/solve/solve.py`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/reverse-wordle/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
