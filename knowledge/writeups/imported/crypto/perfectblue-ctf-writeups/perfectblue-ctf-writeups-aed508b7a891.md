# License Check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DC2DC1E582129B9`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/easyctf-2018/License Check/solve.py
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/easyctf-2018/License%20Check/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018
**Difficulty:** 

## Description

sums everything left of @ and xors everything right of @ over 0xaed0dea result should be target (hardcoded) takes license key in blocks of 4 and xors them interpreted in base 30 that xor target should be 0xaecbcc2 (hardcoded as well)

## Concept

sums everything left of @ and xors everything right of @ over 0xaed0dea result should be target (hardcoded) takes license key in blocks of 4 and xors them interpreted in base 30 that xor target should be 0xaecbcc2 (hardcoded as well)

## Objective

Use the documented License Check script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- License Check
- crypto

## Phases

### analysis: Review the documented script

sums everything left of @ and xors everything right of @ over 0xaed0dea result should be target (hardcoded) takes license key in blocks of 4 and xors them interpreted in base 30 that xor target should be 0xaecbcc2 (hardcoded as well)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: License Check

Run the documented License Check script with challenge-specific values.

```python
string = "mzisthebest@notarealemail.com"
sice = 0xaed0dea
encounter = 0
#sums everything left of @ and xors everything right of @ over 0xaed0dea
for i in string:
    if i == "@":
        encounter = 1
    if encounter == 1:
        sice ^= ord(i)
    else:
        sice += ord(i)
#result should be target (hardcoded)
target = 0x0AED12F1
assert sice == target

flag = "00010001000142B0"
asdf = 0
#takes license key in blocks of 4 and xors them interpreted in base 30
for a in range(4):
    current = flag[4*a:4*a+4]
    asdf ^= int(current, 30)
print asdf
#that xor target should be 0xaecbcc2 (hardcoded as well)
assert asdf ^ target == 0xaecbcc2

print flag
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/easyctf-2018/License Check/solve.py`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/easyctf-2018/License%20Check/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
