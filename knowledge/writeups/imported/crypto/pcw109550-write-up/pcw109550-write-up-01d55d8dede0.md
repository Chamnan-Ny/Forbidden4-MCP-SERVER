# Karen Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E9C74E4431C414A`
> Repository: pcw109550/write-up
> Original path: 2022/zer0pts/Karen/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/zer0pts/Karen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

Problem source: n = 70, p is 512 bit prime. x is 1 by n matrix which its elements are chosen randomly in Zmod(p). A is n by m matrix which elements are chosen randomly in Zmod(2). m = 351 which is flag's bit length. Single row's A will be substituted to Integer(flag).bits(). We only know p and h = x * A(1 by m matrix). Our goal is to recover every element of A and recover flag.

## Concept

Problem source: n = 70, p is 512 bit prime. x is 1 by n matrix which its elements are chosen randomly in Zmod(p). A is n by m matrix which elements are chosen randomly in Zmod(2). m = 351 which is flag's bit length. Single row's A will be substituted to Integer(flag).bits(). We only know p and h = x * A(1 by m matrix). Our goal is to recover every element of A and recover flag.

## Objective

Reproduce the documented solution for Karen Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Guess the paper!

## Tools

python, sage

## Phases

### analysis: Analysis

Problem source: n = 70, p is 512 bit prime. x is 1 by n matrix which its elements are chosen randomly in Zmod(p). A is n by m matrix which elements are chosen randomly in Zmod(2). m = 351 which is flag's bit length. Single row's A will be substituted to Integer(flag).bits(). We only know p and h = x * A(1 by m matrix). Our goal is to recover every element of A and recover flag.

```python
with open("flag.txt", "rb") as f:
    flag = int.from_bytes(f.read(), "big")

n = 70
m = flag.bit_length()
assert n < m
p = random_prime(2**512)

F = GF(p)
x = random_matrix(F, 1, n)
A = random_matrix(ZZ, n, m, x=0, y=2)
A[randint(0, n-1)] = vector(ZZ, Integer(flag).bits())
h = x*A

print(p)
print(list(h[0]))
```

### analysis: Guess the paper!

The problem reminds me of knapsack cipher, or 0/1 knapsack problem. The hard part is that, we only know the encrypted message, not public key. This problem is called the Hidden Subset Sum Problem. The paper: A Polynomial-Time Algorithm for Solving the Hidden Subset Sum which was accepted to CRYPTO20 shows the state-of-art algorithm to solve this specfic problem. The paper even provides juicy sagemath code :D. So, does the given contraint: n = 70 and m = 351 are feasible to be solved? Yes, the pa

Documented artifact:
<REDACTED_FLAG>

**Expected:** shows the state-of-art algorithm to solve this specfic problem.

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/zer0pts/Karen/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/zer0pts/Karen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
