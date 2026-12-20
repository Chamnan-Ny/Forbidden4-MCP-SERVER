# LAXT (ppc, 145p, 49 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8435D9C03B9E8E1`
> Repository: p4-team/ctf
> Original path: 2018-11-24-asis-finals/ppc_laxt/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/ppc_laxt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 11 24 Asis Finals
**Difficulty:** 

## Description

Public 2018 11 24 asis finals write-up for LAXT (ppc, 145p, 49 solved).

## Concept

Public 2018 11 24 asis finals write-up for LAXT (ppc, 145p, 49 solved).

## Objective

Reproduce the documented solution for LAXT (ppc, 145p, 49 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
| for a give number like 2018 please construct each integer from 0 to 100, with the |
| digits of it, for example: 96 = 12 * 8 + 0, 10 = 2 + 8 + 1 * 0 and 54 = 8**2 - 10 |
| you can also see the evaluation function for ervey provided expression like above |
| Your options: 
 	 [E]valuation function for expressions
 	 [C]ontinue to solve

the number for you in this task is n = 9178

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def laxt(expr, num):
    ops = ' %&()*+-/<>^|~'
    nude = expr.translate(None, ops)
    try:
        if set(nude) == set(num):
            flag, val = True, eval(expr)
        else:
            flag, val = False, None
    except:
        flag, val = False, None  
    return flag, val
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def calculate(number, i):
    ops = '$%&*+-/<>^|~'
    for perm in itertools.permutations(list(number)):
        for parenthesis1 in range(len(perm) - 1):
            for parenthesis2 in range(parenthesis1, len(perm) - 1):
                for op in itertools.product(list(ops), repeat=len(perm) - 1):
                    equation = combine(perm, op, parenthesis1, parenthesis2)
                    try:
                        if eval(equation) == i:
                            return equation
                    except:
                        pass
    print("No configuration found for " + str(number) + " " + str(i))
    sys.exit(0)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-11-24-asis-finals/ppc_laxt/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/ppc_laxt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
