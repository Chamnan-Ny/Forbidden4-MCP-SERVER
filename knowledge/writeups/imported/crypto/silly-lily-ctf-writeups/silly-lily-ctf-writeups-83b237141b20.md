# BabyRSA1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-398F1B5643A9945A`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_DawgCTF/Crypto/BabyRSA1/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_DawgCTF/Crypto/BabyRSA1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2025 DawgCTF
**Difficulty:** 

## Description

You think your Algebra skills are pretty good huh? Well let's test it out. Challenge Files: source.py, output.txt

## Concept

Reproduce the documented solution for BabyRSA1 and recover the flag.

## Objective

Reproduce the documented solution for BabyRSA1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solving for $q$
- Solving for $q$ (command 2)
- Solving for $q$ (command 3)
- Solving for $p$

## Tools

python

## Phases

### analysis: Solving for $q$

We can use $x$ and $y$ to solve for $q$: We multiply $x$ by $c$ and $y$ by $a$: Next we subtract the equations to remove the $p$ variable: Next we isolate the $q$ variable:

Documented artifact:
\{2}
& x & = ap+bq\\
& y & = cp+dq\\
\

### analysis: Solving for $q$ (command 2)

We can use $x$ and $y$ to solve for $q$: We multiply $x$ by $c$ and $y$ by $a$: Next we subtract the equations to remove the $p$ variable: Next we isolate the $q$ variable:

Documented artifact:
\{2}
& cx & = acp+bcq\\
& ay & = acp+adq\\\\
\

### analysis: Solving for $q$ (command 3)

We can use $x$ and $y$ to solve for $q$: We multiply $x$ by $c$ and $y$ by $a$: Next we subtract the equations to remove the $p$ variable: Next we isolate the $q$ variable:

Documented artifact:
\{1}
& cx-ay = acp-acp+bcq-adq\\
& cx-ay = bcq-adq\\
\

### analysis: Solving for $p$

We solve $x$ for $p$:

Documented artifact:
\{1}
& ap+bq = x\\
& ap = x-bq\\
& p = \{a}\\
\

### analysis: Deriving $d$

We can use primes $p$ and $q$ to compute $\phi(N)$ And we compute he decryption key $d$ by finding the inverse of $e$ modulo $\phi(N)$:

Documented artifact:
\{1}
& \phi(N) = \phi(pq) = (p-1)(q-1)
\

### analysis: Deriving $d$ (command 2)

We can use primes $p$ and $q$ to compute $\phi(N)$ And we compute he decryption key $d$ by finding the inverse of $e$ modulo $\phi(N)$:

Documented artifact:
\{1}
& ed = 1 \mod(\phi(N))\\
& d = e^{-1} \mod(\phi(N))\\
\

### flag_recovery: Flag

# soln.py
q = (c*x-a*y)//(c*b-a*d)
p = (x-b*q)//a

phi = (p-1)*(q-1)

e = 0x10001

d = pow(e,-1,phi)

pt = pow(ct,d,N)
pt = long_to_bytes(pt)

print(pt.decode())

```python
# soln.py
q = (c*x-a*y)//(c*b-a*d)
p = (x-b*q)//a

phi = (p-1)*(q-1)

e = 0x10001

d = pow(e,-1,phi)

pt = pow(ct,d,N)
pt = long_to_bytes(pt)

print(pt.decode())
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_DawgCTF/Crypto/BabyRSA1/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_DawgCTF/Crypto/BabyRSA1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
