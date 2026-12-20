# lork

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99913B6CC20B33B8`
> Repository: onealmond/hacking-lab
> Original path: circlecitycon-2021/lork/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/lork/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Circlecitycon 2021
**Difficulty:** 

## Description

Functions in given lib module *lib-<REDACTED_HASH>.py* wasted lots of time to create objects. Result of each function is related to the depth of objects. Analyzed the results with test data, I rewrote the *lib* module as below. With faster version of *lib* module, *flag-<REDACTED_HASH>.py* printed the flag.

## Concept

Functions in given lib module *lib-<REDACTED_HASH>.py* wasted lots of time to create objects. Result of each function is related to the depth of objects. Analyzed the results with test data, I rewrote the *lib* module as below. With faster version of *lib* module, *flag-<REDACTED_HASH>.py* printed the flag.

## Objective

Reproduce the documented solution for lork and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
class 我:
    def __init__(self, n=None):
        self.n = n
        self.depth = 0

def 非(a):
    h = 我()
    h.depth = a
    return h

def 常(a):
    return a.depth

def 需(a):
    return a

def 要(a, b):
    h = 我()
    h.depth = a.depth + b.depth
    return h

def 放(a, b):
    h = 我()
    h.depth = a.depth - b.depth
    return h

def 屁(a, b):
    h = 我()
    h.depth = a.depth * b.depth
    return h

def 然(a, b):
    h = 我()
    h.depth = a.depth % b.depth
    return h

def 後(a, b):
    h = 我()
    h.depth = pow(a.depth, b.depth)
    return h

def 睡(a, b, m):
    h = 我()
    h.depth = pow(a.depth, b.depth, m.depth)
    return h

def 覺(n):
    print(chr(常(n)), end="", flush=True)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `circlecitycon-2021/lork/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/lork/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
