# Hyper512

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC2E61730326CA46`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/Hyper512/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Hyper512/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

I don’t know how to design a secure stream cipher, but a large key space should be sufficient to block most attacks right?

## Concept

The bit function is defined as: We know that $x,y,z,w$ are just LFSR combined with itself, which may or may not have a different feedback polynomial, but they are still 128 bits LFSR that we can discuss later. The important thing is about how it combines $x,y,z,w$ to output. Construct its truth table and we can analyze it with sage, and its algebraic normal form is: $$ f(x,y,z,w)=x*y*z+x*y*w+x*z*w+y*w+y+z $$ We can try to see if $f(x)$ correlates with any of $x,y,z,w$. Writing some code and we can see $f$ correlates with $x,y,z,w$ with probability $0.5,0.625,0.625,0.375$ respectively. So correlation attack is possible. But every LFSR have 128 bits of state, naive correlation attack would req

## Objective

Reproduce the documented solution for Hyper512 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis

## Tools

python, sage

## Phases

### analysis: Analysis

The bit function is defined as: We know that $x,y,z,w$ are just LFSR combined with itself, which may or may not have a different feedback polynomial, but they are still 128 bits LFSR that we can discuss later. The important thing is about how it combines $x,y,z,w$ to output. Construct its truth table and we can analyze it with sage, and its algebraic normal form is: $$ f(x,y,z,w)=x*y*z+x*y*w+x*z*w+y*w+y+z $$ We can try to see if $f(x)$ correlates with any of $x,y,z,w$. Writing some code and we c

```python
def bit(self):
    x = self.lfsr1() ^ self.lfsr1() ^ self.lfsr1()
    y = self.lfsr2()
    z = self.lfsr3() ^ self.lfsr3() ^ self.lfsr3() ^ self.lfsr3()
    w = self.lfsr4() ^ self.lfsr4()
    return (
        sha256(str((3 * x + 1 * y + 4 * z + 2 * w + 3142)).encode()).digest()[0] & 1
    )
```

**Expected:** output.

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/Hyper512/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Hyper512/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
