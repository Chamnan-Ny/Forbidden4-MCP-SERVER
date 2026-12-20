# iRoot (crypto 300)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FCEADB747D9CCF1`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/iroot/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/iroot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for iRoot (crypto 300).

## Concept

Public 2016 11 17 qiwi 2016 write-up for iRoot (crypto 300).

## Objective

Reproduce the documented solution for iRoot (crypto 300) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
c = 2044619806634581710230401748541393297937319
n = 92164540447138944597127069158431585971338721360079328713704210939368383094265948407248342716209676429509660101179587761913570951794712775006017595393099131542462929920832865544705879355440749903797967940767833598657143883346150948256232023103001435628434505839331854097791025034667912357133996133877280328143

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import gmpy2
from src.crypto_commons.generic import long_to_bytes

def main():
    c = 2044619806634581710230401748541393297937319
    n = 92164540447138944597127069158431585971338721360079328713704210939368383094265948407248342716209676429509660101179587761913570951794712775006017595393099131542462929920832865544705879355440749903797967940767833598657143883346150948256232023103001435628434505839331854097791025034667912357133996133877280328143
    for i in range(2, 10):
        root = gmpy2.iroot(c, i)[0]
        if root**i == c:
            print(i, long_to_bytes(root))

main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
c = 2044619806634581710230401748541393297937319
n = 92164540447138944597127069158431585971338721360079328713704210939368383094265948407248342716209676429509660101179587761913570951794712775006017595393099131542462929920832865544705879355440749903797967940767833598657143883346150948256232023103001435628434505839331854097791025034667912357133996133877280328143

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import gmpy2
from src.crypto_commons.generic import long_to_bytes

def main():
    c = 2044619806634581710230401748541393297937319
    n = 92164540447138944597127069158431585971338721360079328713704210939368383094265948407248342716209676429509660101179587761913570951794712775006017595393099131542462929920832865544705879355440749903797967940767833598657143883346150948256232023103001435628434505839331854097791025034667912357133996133877280328143
    for i in range(2, 10):
        root = gmpy2.iroot(c, i)[0]
        if root**i == c:
            print(i, long_to_bytes(root))

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/iroot/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/iroot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
