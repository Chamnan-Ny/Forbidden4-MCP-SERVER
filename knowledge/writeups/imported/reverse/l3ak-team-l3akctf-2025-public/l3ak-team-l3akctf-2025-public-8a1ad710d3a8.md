# math is key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE828358653D9535`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/math-is-key/solution/solve.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/math-is-key/solution/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

Math is key is a simple number checker implemented in C. It performs basic arithmetic but with a twist: the addition, multiplication, etc are all done *very* inefficiently and are all overly complex. Along with this, they are also inlined and optimized, making it even more painful to reverse engineer.

## Concept

Math is key is a simple number checker implemented in C. It performs basic arithmetic but with a twist: the addition, multiplication, etc are all done *very* inefficiently and are all overly complex. Along with this, they are also inlined and optimized, making it even more painful to reverse engineer.

## Objective

Reproduce the documented solution for math is key and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 123, 0x1fca527
789, 0x1FCA7C1
545, 0x1FCA6CD

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from sympy import symbols, interpolate
from sympy import simplify

data = [(123, 0x1FCA527), (789, 0x1FCA7C1), (545, 0x1FCA6CD)]
x = symbols('x')
poly = interpolate(data, x)
print("Simplified:", simplify(poly))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
123, -0x581fa8a81609
456, -0x581fa8a81222
789, -0x581fa8a80e3b
101112, -0x581fa8a37692

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from math import prod

primes = [7, 857, 2837, 19843]
lcm = prod(primes)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 5663311617
32297665606274
325084835850302300
337711251409
94552598387169670

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Congrats! To decode the flag, please run the following: python -c "a=56633116173229766560627432508483585030230033771125140994552598387169670804300; print(a.to_bytes(32, 'little'))"

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/math-is-key/solution/solve.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/math-is-key/solution/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
