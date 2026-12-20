# listcomp - programming challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1828708F85924853`
> Repository: pwning/public-writeup
> Original path: balsnctf2019/listcomp_ppm/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/balsnctf2019/listcomp_ppm/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Balsnctf 2019
**Difficulty:** 

## Description

listcomp consisted of three simple programming challenges, but the code had to be written as a Python list comprehension expression, and the length of the expression was often fairly limited. Although we were aware that we could have exploited the execution environment, we chose to take the programming challenge at face value.

## Concept

listcomp consisted of three simple programming challenges, but the code had to be written as a Python list comprehension expression, and the length of the expression was often fairly limited. Although we were aware that we could have exploited the execution environment, we chose to take the programming challenge at face value.

## Objective

Reproduce the documented solution for listcomp - programming challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1
- Part 2
- Part 3

## Tools

python

## Phases

### analysis: Part 1

All we have to do is add up pairs of numbers, provided one line at a time. This is easy:

**Expected:** [print(sum(map(int,input().split())))for _ in range(int(input()))]

### analysis: Part 2

This was the really brutally hard part for us. The challenge is to solve a knapsack problem with a small bound on the cost, which can be solved using a dynamic programming approach. However, we were only allowed 200 characters to do this. For each line of input, we update an array representing the best possible outcome for each total cost. In regular code, this looks like this: We converted everything into a bunch of crazy nested list comprehensions, applying some classic Python golf tricks in t

Documented artifact:
n, m = map(int, input().split())
d = [0] * (m+1)
for i in range(n):
    v, c = map(int, input().split())
    d = [max(d[j], 0 if j < c else d[j-c]+v) for j in range(m+1)]

print(d[-1])

**Expected:** [([d.extend([max(d[j],0if j<c else d[j-c]+v)for v,c in[I()]for j in range(m+1)][d.clear():])for _ in[0]*n],print(d[-1]))for I in[lambda:map(int,input().split())]for n,m in[I()]for d in[[0]*-~m]]

### analysis: Part 3

This was a straightforward task to determine the depth of a tree given an array of parents. This is easy to do: we make an array where each entry is the depth of the corresponding node, and build it up as we read each tree node.

**Expected:** [(input(),[v.append(v[r]+1)for r in map(int,input().split()[1:])],print(max(v)))for v in[[0]]]

## Source

- Repository: `pwning/public-writeup`
- Path: `balsnctf2019/listcomp_ppm/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/balsnctf2019/listcomp_ppm/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
