# badchair

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B11CDA6F11A7B6E5`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/midnightsun-ctf-2018-finals/badchair/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/midnightsun-ctf-2018-finals/badchair/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for badchair.

## Concept

Reproduce the documented solution for badchair and recover the flag.

## Objective

Reproduce the documented solution for badchair and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Try sitting on it and see if it breaks

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
class KeySplitter:
    
    def __init__(self, numshares, threshold):
        self.splitter = Shamir(numshares, threshold)
        self.numshares = numshares
        self.threshold = threshold

    def split(self, key):
        xshares = [''] * self.numshares
        yshares = [''] * self.numshares
        for char in key:
            xcords, ycords = self.splitter.split(ord(char))
            for idx in range(self.numshares):
                xshares[idx] += chr(xcords[idx])
                yshares[idx] += chr(ycords[idx])
        return zip(xshares, yshares)
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/midnightsun-ctf-2018-finals/badchair/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/midnightsun-ctf-2018-finals/badchair/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
