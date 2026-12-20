# BabyRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BBE5AAAC61574E8`
> Repository: I-am-p0wer/CTF-Writeups
> Original path: 0xV0IDCTF/BabyRSA/README.md
> Source: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/BabyRSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 XV 0 IDCTF
**Difficulty:** 

## Description

Public 0 xv 0 idctf write-up for BabyRSA.

## Concept

Public 0 xv 0 idctf write-up for BabyRSA.

## Objective

Reproduce the documented solution for BabyRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

eが小さい

```python
N = 19079856583289673796614740682547240911232879513633706098802604985095556642330220283283556892618622484792206129011044708995617628773368301744462093428195884268359866907303313493659589337507409006909390771915375074230640919979454550183503948854556278583689931199652174750386122666416897255248410037067223913453
e = 3  
c = 1678720587246671095744837808048280852040449638117561797172368829524200937354150960812322848174650642065474879850090979971953009065034874095987325080804392583680843658434149 

def iroot(n, k):
    low, high = 0, n
    while low <= high:
        mid = (low + high) // 2
        p = pow(mid, k)
        if p == n:
            return mid
        if p < n:
            low = mid + 1
        else:
            high = mid - 1

# m^e<N ならNは使わずcのe乗根をとるだけ
m = iroot(c, e)

# フラグの表示
flag = m.to_bytes((m.bit_length() + 7) // 8, "big").decode()
print(f"FLAG: {flag}")
```

## Source

- Repository: `I-am-p0wer/CTF-Writeups`
- Path: `0xV0IDCTF/BabyRSA/README.md`
- Commit: `d57a6c7da6af93620fc81a6a5864ab8310906225`
- URL: https://github.com/I-am-p0wer/CTF-Writeups/blob/d57a6c7da6af93620fc81a6a5864ab8310906225/0xV0IDCTF/BabyRSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
