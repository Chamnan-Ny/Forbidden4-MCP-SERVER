# logloglog Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB2ADBE5BC6DC4F6`
> Repository: pcw109550/write-up
> Original path: 2022/angstromCTF/logloglog/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/angstromCTF/logloglog/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

What rolls down stairs, alone or in pairs? Source Output

## Concept

The problem asks use to find e's lsbs, which is flag. I know flagbits = 880, so we need 880 lsbs of e. To find out e, I must solve the DLP(discrete logarithm problem) over modulo p which is prime.

## Objective

Reproduce the documented solution for logloglog Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Pohlig Hellman Algorithm

## Tools

python, sage

## Phases

### analysis: Analysis

The problem asks use to find e's lsbs, which is flag. I know flagbits = 880, so we need 880 lsbs of e. To find out e, I must solve the DLP(discrete logarithm problem) over modulo p which is prime.

```python
q = 127049168626532606399765615739991416718436721363030018955400489736067198869364016429387992001701094584958296787947271511542470576257229386752951962268029916809492721741399393261711747273503204896435780180020997260870445775304515469411553711610157730254858210474308834307348659449375607755507371266459204680043
p = q * 2^1024 + 1

assert p in Primes()

nbits = p.nbits()-1

e = randbits(nbits-flagbits)
e <<= flagbits
e |= flag

K = GF(p)
g = K.multiplicative_generator()
a = g^e

print(hex(p))
print(g)
print(hex(a))
print(flagbits)
```

### analysis: Pohlig Hellman Algorithm

Given DLP is defined over field modulo prime p with generator g, having order n = p - 1 since p is prime. We know the factorization of n = p - 1 = q * 2 1024. We cannot apply Pohlig Hellman Algorithm for every factor of n because n is not smooth, having factor as prime q which size is 1024 bits. Luckily we do not need to recover entire e, but only 880 lsbs of it. That means only knowing the result of e mod (2 1024) is enough to recover the flag. Only apply Pohlig Hellman algorithm for factor 2 1

Documented artifact:
<REDACTED_FLAG>

**Expected:** output: logloglog.

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/angstromCTF/logloglog/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/angstromCTF/logloglog/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
