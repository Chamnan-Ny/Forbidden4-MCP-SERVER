# bruteforce check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C51A7958CDA4F8FD`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: walk-in-the-forest/src/bruteforce_check.py
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/walk-in-the-forest/src/bruteforce_check.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

test values from 0 to 255 in binary predict labels using the model

## Concept

test values from 0 to 255 in binary predict labels using the model

## Objective

Use the documented bruteforce check script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- bruteforce check
- miscellaneous

## Phases

### analysis: Review the documented script

test values from 0 to 255 in binary predict labels using the model

**Expected:** The script's inputs and assumptions match the target.

### exploitation: bruteforce check

Run the documented bruteforce check script with challenge-specific values.

```python
import pickle
with open('model.pkl', 'rb') as f:
    clf = pickle.load(f)

# test values from 0 to 255 in binary
X = []
for i in range(256):
    bitstring = format(i, '08b')
    bitstring = list(bitstring)
    X.append(bitstring)

# predict labels using the model
y = clf.predict(X)

def get_rows_for_label(label):
    rows = []
    for i in range(len(y)):
        if y[i] == label:
            rows.append(X[i])
    return rows

for i in range(1, 10):
    print(f'\n\nLabel {i}:')
    for row in get_rows_for_label(i):
        print(chr(int(''.join(row), 2)), end='')
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `walk-in-the-forest/src/bruteforce_check.py`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/walk-in-the-forest/src/bruteforce_check.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
