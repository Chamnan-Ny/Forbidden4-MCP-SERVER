# Improve the quality (Crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBE4DDDA753E009C`
> Repository: p4-team/ctf
> Original path: 2018-03-24-securinets/crypto_quality/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-24-securinets/crypto_quality/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** 2018 03 24 Securinets
**Difficulty:** 

## Description

Public 2018 03 24 securinets write-up for Improve the quality (Crypto).

## Concept

Public 2018 03 24 securinets write-up for Improve the quality (Crypto).

## Objective

Reproduce the documented solution for Improve the quality (Crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
prime = 962280654317
x = 518459267012
y = 339109212996
A = 658974
B = (y^2 - x^3 - A*x) %prime
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
K. = GF(prime)
E = EllipticCurve(K,[A,B])
P = E([x,y]) # generator point

solutions = []
for px,py in data:
    Q = E([px,py])
    solution = P.discrete_log(Q)
    print(px,py, solution)
    solutions.append(solution)
print(solutions)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
large_string = "".join([str(ki) for ki in solutions])
print("".join(map(lambda x: chr(int(x)), chunk(large_string, 2))))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
CONVERT THIS TO LOWER CASE FIRST :
THIS IMAGE CONTAINS THE FLAG, TRY TO GET IT
THE SUBMITTED FLAG MUST BE IN THIS FORMAT: 
FLAG-EC[WHAT YOU'LL FIND IN THE IMAGE]
IMAGE URL:
HTTP://CRYPTO.CTFSECURINETS.COM/1/STEG-PART.PNG

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-24-securinets/crypto_quality/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-24-securinets/crypto_quality/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
