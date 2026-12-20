# ClusterRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A25164BB619F0318`
> Repository: ZimengXiong/picoCTF2026Writeups
> Original path: docs/problems/clusterrsa.md
> Source: https://github.com/ZimengXiong/picoCTF2026Writeups/blob/28f0905621dfcba45df3da2f4f686054deadfcfc/docs/problems/clusterrsa.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

We are given message.txt: Together with the hints: 1. RSA usually means two primes, but what if someone got greedy? 2. Prime factors decomposition. that tells us the problem is the modulus, not the exponent, padding, or message format. The title also nudges us in the same direction: if the primes are "clustered," we should expect them to sit very close to a common size. The first thing we want from our solver is a rough estimate of that size. A simple fourth-root helper is enough: When we run that, we land at: Instead of throwing generic factorization tools at n, we can try searching for prime divisors in a narrow window around that fourth root: The first factor we recover that way is: Once

## Concept

We are given message.txt: Together with the hints: 1. RSA usually means two primes, but what if someone got greedy? 2. Prime factors decomposition. that tells us the problem is the modulus, not the exponent, padding, or message format. The title also nudges us in the same direction: if the primes are "clustered," we should expect them to sit very close to a common size. The first thing we want from our solver is a rough estimate of that size. A simple fourth-root helper is enough: When we run that, we land at: Instead of throwing generic factorization tools at n, we can try searching for prime divisors in a narrow window around that fourth root: The first factor we recover that way is: Once

## Objective

Reproduce the documented solution for ClusterRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

We are given message.txt: Together with the hints: 1. RSA usually means two primes, but what if someone got greedy? 2. Prime factors decomposition. that tells us the problem is the modulus, not the exponent, padding, or message format. The title also nudges us in the same direction: if the primes are "clustered," we should expect them to sit very close to a common size. The first thing we want from our solver is a rough estimate of that size. A simple fourth-root helper is enough: When we run th

```python
n = 8749002899132047699790752490331099938058737706735201354674975134719667510377522805717156720453193651

def iroot4(x):
    lo, hi = 0, 1 << ((x.bit_length() + 3) // 4 + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** 4 <= x:
            lo = mid
        else:
            hi = mid
    return lo

approx = iroot4(n)
print(approx)
```

**Expected:** n = 8749002899132047699790752490331099938058737706735201354674975134719667510377522805717156720453193651
e = 65537
ct = 2630159242114455882250729812770100011736485763047361297871782218963814793905003742546116295910618429
...
9671406556917033398285235
...
9671406556917033397931773
...
9671406556917033398314601
9671406556917033398439721
9671406556917033398454847
...
n =
9671406556917033397931773 *
9671406556917033398314601 *
9671406556917033398439721 *
9671406556917033398454847
...
<REDACTED_FLAG>

### exploitation: Solve (command 2)

We are given message.txt: Together with the hints: 1. RSA usually means two primes, but what if someone got greedy? 2. Prime factors decomposition. that tells us the problem is the modulus, not the exponent, padding, or message format. The title also nudges us in the same direction: if the primes are "clustered," we should expect them to sit very close to a common size. The first thing we want from our solver is a rough estimate of that size. A simple fourth-root helper is enough: When we run th

```python
from sympy import isprime

factors = []
remaining = n

for cand in range(approx - 500000, approx + 500000):
    if remaining % cand == 0 and isprime(cand):
        factors.append(cand)
        remaining //= cand

if isprime(remaining):
    factors.append(remaining)

print(factors)
```

**Expected:** n = 8749002899132047699790752490331099938058737706735201354674975134719667510377522805717156720453193651
e = 65537
ct = 2630159242114455882250729812770100011736485763047361297871782218963814793905003742546116295910618429
...
9671406556917033398285235
...
9671406556917033397931773
...
9671406556917033398314601
9671406556917033398439721
9671406556917033398454847
...
n =
9671406556917033397931773 *
9671406556917033398314601 *
9671406556917033398439721 *
9671406556917033398454847
...
<REDACTED_FLAG>

### exploitation: Solve (command 3)

We are given message.txt: Together with the hints: 1. RSA usually means two primes, but what if someone got greedy? 2. Prime factors decomposition. that tells us the problem is the modulus, not the exponent, padding, or message format. The title also nudges us in the same direction: if the primes are "clustered," we should expect them to sit very close to a common size. The first thing we want from our solver is a rough estimate of that size. A simple fourth-root helper is enough: When we run th

```python
from sympy import mod_inverse

e = 65537
ct = 2630159242114455882250729812770100011736485763047361297871782218963814793905003742546116295910618429
factors = [
    9671406556917033397931773,
    9671406556917033398314601,
    9671406556917033398439721,
    9671406556917033398454847,
]

phi = 1
for p in factors:
    phi *= (p - 1)

d = mod_inverse(e, phi)
m = pow(ct, d, n)
print(bytes.fromhex(format(m, "x")).decode())
```

**Expected:** n = 8749002899132047699790752490331099938058737706735201354674975134719667510377522805717156720453193651
e = 65537
ct = 2630159242114455882250729812770100011736485763047361297871782218963814793905003742546116295910618429
...
9671406556917033398285235
...
9671406556917033397931773
...
9671406556917033398314601
9671406556917033398439721
9671406556917033398454847
...
n =
9671406556917033397931773 *
9671406556917033398314601 *
9671406556917033398439721 *
9671406556917033398454847
...
<REDACTED_FLAG>

## Source

- Repository: `ZimengXiong/picoCTF2026Writeups`
- Path: `docs/problems/clusterrsa.md`
- Commit: `28f0905621dfcba45df3da2f4f686054deadfcfc`
- URL: https://github.com/ZimengXiong/picoCTF2026Writeups/blob/28f0905621dfcba45df3da2f4f686054deadfcfc/docs/problems/clusterrsa.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
