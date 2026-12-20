# 8 vers 10

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-801255F59CAE763A`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Misc/8vers10.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Misc/8vers10.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Public 404 ctf 2022 write-up for 8 vers 10.

## Concept

Reproduce the documented solution for 8 vers 10 and recover the flag.

## Objective

Reproduce the documented solution for 8 vers 10 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import matplotlib.pyplot as plt

with open("8vers10.txt") as f:
    data = [float(x) for x in f.read().strip().split("\n")]

plt.figure()
plt.plot(data[:500])
plt.show()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
bits = []
maximum = 0
for i in range(len(data)-1):
    if data[i] = 0:
        bits.append(str(int(maximum >= 1.5)))
        maximum = 0
    maximum = max(maximum, data[i])
bits.append(str(int(maximum >= 1.5)))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from encdec8b10b import EncDec8B10B

groups = ["".join(bits[i:i+10]) for i in range(0,len(bits), 10)]

decoded = []
for x in groups:
    decoded.append(EncDec8B10B.dec_8b10b(int(x, 2))[1])
print(bytes(decoded))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Misc/8vers10.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Misc/8vers10.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
