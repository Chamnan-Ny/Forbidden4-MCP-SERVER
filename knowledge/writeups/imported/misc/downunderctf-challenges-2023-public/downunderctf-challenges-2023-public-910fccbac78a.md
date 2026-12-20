# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-482DE7B864896636`
> Repository: downunderctf/Challenges_2023_Public
> Original path: beginner/welcome-to-ductf/solve/solve.py
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/welcome-to-ductf/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

Thank you Joseph, I'm stealing your flipper from last year! Flag Instructions to Locator!

## Concept

Thank you Joseph, I'm stealing your flipper from last year! Flag Instructions to Locator!

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Phases

### analysis: Review the documented script

Thank you Joseph, I'm stealing your flipper from last year! Flag Instructions to Locator!

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
# Thank you Joseph, I'm stealing your flipper from last year!
_FLIPS = ['?', '¿', '\'', ',', ',', '\'', '[', ']', ']', '[', '!', '¡', 'a', 'ɐ', 'b', 'q', 'c', 'ɔ', 'd', 'p', 'e', 'ǝ', 'f', 'ɟ', 'g', 'ƃ', 'h', 'ɥ', 'i', 'ᴉ', 'j', 'ɾ', 'k', 'ʞ', 'l', 'l', 'm', 'ɯ', 'n', 'u', 'p', 'd', 'q', 'b', 'r', 'ɹ', 's', 's', 't', 'ʇ', 'u', 'n', 'v', 'ʌ', 'w', 'ʍ', 'x', 'x', 'y', 'ʎ', 'z', 'z', 'A', '∀', 'B', 'q', 'C', 'Ɔ', 'D', 'D', 'E', 'Ǝ', 'F', 'Ⅎ', 'G', 'פ', 'I', 'I', 'F', 'ſ', 'K', 'ʞ', 'L', '˥', 'M', 'W', 'N', 'N', 'O', 'O', 'P', 'Ԁ', 'Q', 'Q', 'R', 'ɹ', 'S', 'S', 'T', '┴', 'U', '∩', 'V', 'Λ', 'W', 'M', 'X', 'X', 'Y', '⅄', 'Z', 'Z', '0', '0', '1', 'Ɩ', '2', 'ᄅ', '3', 'Ɛ', '4', 'ㄣ', '5', 'ϛ', '6', '9', '7', 'ㄥ', '8', '8', '9', '6', '(', ')', ')', '(', '', '>', '<', '"', '„']
FLIPS = { _FLIPS[i]: _FLIPS[i+1] for i in range(0, len(_FLIPS), 2) }
FLIPS |= { _FLIPS[i+1]: _FLIPS[i] for i in range(0, len(_FLIPS), 2) }

upside_down = open('../publish/++ɐ.ɟʇɔnp-oʇ-ǝɯoɔlǝʍ', 'r').read().splitlines()
flipped = list('\n'.join([s[::-1] for s in upside_down[::-1]]))
for i, c in enumerate(flipped):
    if c in FLIPS:
        flipped[i] = FLIPS[c]

flipped = ''.join(flipped)
print(flipped)

# Flag Instructions to Locator!
print("THE FLAG IS ON THE VARIABLE NAMED 'HappyHour'")
print("Alternatively, run this over at: https://aussieplusplus.vercel.app/")
print(":D")
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `beginner/welcome-to-ductf/solve/solve.py`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/welcome-to-ductf/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
