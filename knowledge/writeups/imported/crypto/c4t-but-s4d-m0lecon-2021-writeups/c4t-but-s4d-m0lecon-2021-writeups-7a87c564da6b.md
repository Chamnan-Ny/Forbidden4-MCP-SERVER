# m0leCon CTF 2021 Teaser — Giant log

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-551B2F8EA6FD5455`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: crypto/Giant log/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Giant%20log/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The main goal of the challenge is simple: we just need to calculate a discrete logarithm in _very huge_ numbers. The challenge server generates a random number x ∈ [1, p], calculates y = g ^ x (mod p^1000) and prints y, then we need to find x in 60 seconds. It's obvious that running the discrete logarithm directly will be inefficient, so we need to use a different approach. When you see a prime power (such as p^1000 in our case), you might think of p-adic numbers. I'll try to briefly explain what it is. Suppose you have a prime p and an integer x. You always can write x as sum: And x represented that way is a p-adic number. You could use something similar when you wrote a number in a binary

## Concept

The main goal of the challenge is simple: we just need to calculate a discrete logarithm in _very huge_ numbers. The challenge server generates a random number x ∈ [1, p], calculates y = g ^ x (mod p^1000) and prints y, then we need to find x in 60 seconds. It's obvious that running the discrete logarithm directly will be inefficient, so we need to use a different approach. When you see a prime power (such as p^1000 in our case), you might think of p-adic numbers. I'll try to briefly explain what it is. Suppose you have a prime p and an integer x. You always can write x as sum: And x represented that way is a p-adic number. You could use something similar when you wrote a number in a binary

## Objective

Reproduce the documented solution for m0leCon CTF 2021 Teaser — Giant log and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, sage

## Phases

### exploitation: Solution

The main goal of the challenge is simple: we just need to calculate a discrete logarithm in _very huge_ numbers. The challenge server generates a random number x ∈ [1, p], calculates y = g ^ x (mod p^1000) and prints y, then we need to find x in 60 seconds. It's obvious that running the discrete logarithm directly will be inefficient, so we need to use a different approach. When you see a prime power (such as p^1000 in our case), you might think of p-adic numbers. I'll try to briefly explain wha

Documented artifact:
x = a0 * p^0 + a1 * p^1 + a2 * p^2 + ...

### exploitation: Solution (command 2)

The main goal of the challenge is simple: we just need to calculate a discrete logarithm in _very huge_ numbers. The challenge server generates a random number x ∈ [1, p], calculates y = g ^ x (mod p^1000) and prints y, then we need to find x in 60 seconds. It's obvious that running the discrete logarithm directly will be inefficient, so we need to use a different approach. When you see a prime power (such as p^1000 in our case), you might think of p-adic numbers. I'll try to briefly explain wha

Documented artifact:
y = g ^ x  =>  x = log_g(y) = log(y) / log(g)

### exploitation: Solution (command 3)

The main goal of the challenge is simple: we just need to calculate a discrete logarithm in _very huge_ numbers. The challenge server generates a random number x ∈ [1, p], calculates y = g ^ x (mod p^1000) and prints y, then we need to find x in 60 seconds. It's obvious that running the discrete logarithm directly will be inefficient, so we need to use a different approach. When you see a prime power (such as p^1000 in our case), you might think of p-adic numbers. I'll try to briefly explain wha

```python
# here is some interaction with the challenge server
y = get_y_from_the_server()

# declaration of p-adic integers ring with precision 1000 
Z = Zp(p, prec=1000)

# calculating the logarithm
x_Z = Z(y).log() / Z(g).log()

# lifting the solution to ordinary integers
x = x_Z.lift()

# now we can send x to the server and get the flag
flag = send_x_to_the_server(x)
print(flag)
```

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `crypto/Giant log/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Giant%20log/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
