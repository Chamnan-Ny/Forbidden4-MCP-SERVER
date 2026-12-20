# nDLP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6BB673D9071DC42`
> Repository: titansarus/ASIS-CTF-Final-2021
> Original path: nDLP/Readme.md
> Source: https://github.com/titansarus/ASIS-CTF-Final-2021/blob/b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19/nDLP/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ASIS CTF Final 2021
**Difficulty:** 

## Description

How hard are discrete logarithms problems in Z_n? Try to solve the given DLP.

## Concept

How hard are discrete logarithms problems in Z_n? Try to solve the given DLP.

## Objective

Reproduce the documented solution for nDLP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Solution
- Solution (command 2)

## Tools

python, file, pycryptodome

## Phases

### analysis: Writeup

The file contains a discrete logarithm problem: We should find x and use long_to_bytes to convert it into a string. We have: To find x, we should use Discrete Logarithm. By using factorization tools (Like Alperton) we found that n is not prime. Actually: We need a prime modulus to solve DLP trivially, but our modulus is not prime here. We could use two approaches here. The first approach is to calculate the remainder of y when divided by each prime factor; Then, solve DLP for each of the prime f

```python
x = bytes_to_long(flag)
g = 685780528648223163108441
n = 12588567055208488159342105634949357220607702491616160304212767442540158416811459761519218454720193189
y = pow(g, x, n)
y = 9136134187598897896238293762558529068838567704462064643828064439262538588237880419716728404254970025
```

### exploitation: Solution

Our solution is to use online tools :)) We used Alperton website to solve the DLP problem. It solves it even for composite numbers. We just need to input g as Base, y as Power, and n as Modulus in this site, and after some time, it gives us the general result of this problem: By evaluating the expression above for k=0 and using this simple python script, we can quickly get the flag: The flag is:

```python
from Crypto.Util.number import *

print(long_to_bytes(1936424274652643265366177146994482280350488968204318138649641400181832241265975677))
```

### exploitation: Solution (command 2)

Our solution is to use online tools :)) We used Alperton website to solve the DLP problem. It solves it even for composite numbers. We just need to input g as Base, y as Power, and n as Modulus in this site, and after some time, it gives us the general result of this problem: By evaluating the expression above for k=0 and using this simple python script, we can quickly get the flag: The flag is:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `titansarus/ASIS-CTF-Final-2021`
- Path: `nDLP/Readme.md`
- Commit: `b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19`
- URL: https://github.com/titansarus/ASIS-CTF-Final-2021/blob/b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19/nDLP/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
