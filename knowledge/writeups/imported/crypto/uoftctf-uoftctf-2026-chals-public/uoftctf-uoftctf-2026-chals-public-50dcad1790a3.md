# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29B9F4E8F2A976B3`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: leaked-d/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/leaked-d/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

https://di-mgt.com.au/rsa_factorize_n.html

## Concept

https://di-mgt.com.au/rsa_factorize_n.html

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto

## Tools

pycryptodome

## Phases

### analysis: Review the documented script

https://di-mgt.com.au/rsa_factorize_n.html

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from Crypto.Util.number import long_to_bytes
from random import randint
from math import gcd

# https://di-mgt.com.au/rsa_factorize_n.html

n1=144193923737869044259998596038292537217126517072587407189785154961344425600188709243733103713567903690926695626210849582322575275021963176688615503362430255878068025864333805901831356111202249176714839010151878345993886718863579928588098080351940561045688931786378656665718140998014299097023143181095121810219
e1=65537
d1=12574092103116126584156918631595005114605155027996964036950457918490065036621732354668884564796078087090438462300608898225025828108557296714458055780952572974382089675780912070693778415852291145766476219909978391880801604060224785419022793121117332853938170749724540897211958251465747669952580590146500249193

e2=6767671
c=31703515320997441500407462163885912085193988887521686491271883832485018463764003313655377418478488372329742364292629844576532415828605994734718987367062694340608380583593689052813716395874850039382743513756381017287371000882358341440383454299152364807346068866304481227367259672607408256375720022838698292966

solution_not_found = True

while solution_not_found:
    k = d1 * e1 - 1
    g = randint(2, n1 - 1)
    t = k
    
    while t % 2 == 0:
        t = t // 2
        x = pow(g, t, n1)
        
        if x > 1 and gcd(x - 1, n1) > 1:
            p = gcd(x - 1, n1)
            q = n1 // p
            solution_not_found = False
            break
    
phi = (p-1)*(q-1) 

d2 = pow(e2, -1, phi)

p = pow(c, d2, n1)

print(long_to_bytes(p))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `leaked-d/solve/solve.py`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/leaked-d/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
