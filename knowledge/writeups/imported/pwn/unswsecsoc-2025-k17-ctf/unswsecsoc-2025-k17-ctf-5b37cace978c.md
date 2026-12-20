# ElCamel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A23CA6FD1266FCCB`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: beginner/elcamel/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/beginner/elcamel/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

This challenge is based on the ElGamal encryption scheme...that's basically it... Oh wait let's step through what happens in the source code: Import pre-determined primes p, q, as well as the flag When p, q are printed, we can find that p = 2q+1: p is known as a *safe prime* We use the findGenerator function...keep this function in mind its sus We then play the game! We can control m0, m1...the rest of the game is essentially running the rng function on either m0 or m1, and we have to guess whether m0 or m1 was the input to the rng function. The rng functino is also sus... If we guess at least 38 times correctly, we win, otherwise, we lose (hint hint is 38/50 ~ 75%????)

## Concept

This challenge is based on the ElGamal encryption scheme...that's basically it... Oh wait let's step through what happens in the source code: Import pre-determined primes p, q, as well as the flag When p, q are printed, we can find that p = 2q+1: p is known as a *safe prime* We use the findGenerator function...keep this function in mind its sus We then play the game! We can control m0, m1...the rest of the game is essentially running the rng function on either m0 or m1, and we have to guess whether m0 or m1 was the input to the rng function. The rng functino is also sus... If we guess at least 38 times correctly, we win, otherwise, we lose (hint hint is 38/50 ~ 75%????)

## Objective

Reproduce the documented solution for ElCamel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Back to the Code
- Back to the Code (command 2)

## Tools

pwntools

## Phases

### analysis: Back to the Code

There's a few suspicious things about this code. We'll start with findGenerator: 1. h is a QR 2. g has order q This basically means that g is generator for all the QR's mod~p~! Now let's look at the rng function... This is a TERRIBLE rng function...even though we choose a random number r, essentially all we're doing is (g^r^)^x^...the result is still a QR because g is a QR... We then add the key, which remember is just m0 or m1, onto this power of g, and the result mod~p~ is our random number...

```text
def findGenerator():
    while True:
        h = randbelow(p)
        if pow(h, q, p) != 1:
            continue

        g = pow(h, 2, p)
        if g != 1:
            return g
```

**Expected:** the result is still a QR because g is a QR.

### analysis: Back to the Code (command 2)

There's a few suspicious things about this code. We'll start with findGenerator: 1. h is a QR 2. g has order q This basically means that g is generator for all the QR's mod~p~! Now let's look at the rng function... This is a TERRIBLE rng function...even though we choose a random number r, essentially all we're doing is (g^r^)^x^...the result is still a QR because g is a QR... We then add the key, which remember is just m0 or m1, onto this power of g, and the result mod~p~ is our random number...

```text
def rng(key):
    r = randbelow(p)
    
    c = pow(g, r * x, p)
    c += key

    return c % p
```

**Expected:** the result is still a QR because g is a QR.

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `beginner/elcamel/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/beginner/elcamel/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
