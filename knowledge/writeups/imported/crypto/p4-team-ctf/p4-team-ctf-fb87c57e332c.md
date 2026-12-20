# Lost key (crypto, 334p, 10 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7340A9CFB929BFE9`
> Repository: p4-team/ctf
> Original path: 2019-10-12-hitcon/lost_key/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-12-hitcon/lost_key/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 10 12 Hitcon
**Difficulty:** 

## Description

In the task we get source code. We can connect to a service and we get back RSA encrypted flag. We can also send our own payload and get it encrypted as well. Our payload has restricted length and always includes prefix X: .

## Concept

In the task we get source code. We can connect to a service and we get back RSA encrypted flag. We can also send our own payload and get it encrypted as well. Our payload has restricted length and always includes prefix X: .

## Objective

Reproduce the documented solution for Lost key (crypto, 334p, 10 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- General approach
- Modulus recovery
- Modulus recovery (command 2)
- Modulus recovery (command 3)

## Tools

python

## Phases

### analysis: General approach

The general method for recovering N in such case, is to obtain some multiples of N and calcuate their GCD. If we had total control over the payload we could simply ask for encryption of A and of A^2 and calculate (A^e mod N)^2 - ((A^2)^e mod N). Such difference, by definition, has to be a multiple of N, because you can shift the exponentiation order and move modulo: So if we apply mod N to (A^e mod N)^2 we should get the same value as in ((A^2)^e mod N) therefore it has to be ((A^2)^e mod N) + k

Documented artifact:
(A^e mod N)^2 mod N = (A^e)^2 mod N = (A^e mod N)^2 mod N = (A^e)^2 mod N = (A^2)^e mod N`

### exploitation: Modulus recovery

The idea for modulus recovery is just as above - we want to get from the server a pair of different ciphertexts which mod N would have the same value. Subtracting them will yield k*N. We are going to leverage homomorphic property of textbook RSA: Let's assume we have 4 different values such that: A*B = C*D and each of those values is a valid plaintext with the appropriate prefix. If we encrypt those values separately with textbook RSA and combine them the property will still hold, so: However, t

Documented artifact:
A^e mod N * B^e mod N = (A*B)^e mod N

### exploitation: Modulus recovery (command 2)

The idea for modulus recovery is just as above - we want to get from the server a pair of different ciphertexts which mod N would have the same value. Subtracting them will yield k*N. We are going to leverage homomorphic property of textbook RSA: Let's assume we have 4 different values such that: A*B = C*D and each of those values is a valid plaintext with the appropriate prefix. If we encrypt those values separately with textbook RSA and combine them the property will still hold, so: However, t

Documented artifact:
(A^e mod N * B^e mod N) mod N = (A*B)^e mod N
(C^e mod N * D^e mod N) mod N = (C*D)^e mod N

and since

A*B = C*D

then

(A*B)^e mod N == (C*D)^e mod N

### exploitation: Modulus recovery (command 3)

The idea for modulus recovery is just as above - we want to get from the server a pair of different ciphertexts which mod N would have the same value. Subtracting them will yield k*N. We are going to leverage homomorphic property of textbook RSA: Let's assume we have 4 different values such that: A*B = C*D and each of those values is a valid plaintext with the appropriate prefix. If we encrypt those values separately with textbook RSA and combine them the property will still hold, so: However, t

Documented artifact:
A = x*y
B = z*v
C = x*v
D = y*z

## Source

- Repository: `p4-team/ctf`
- Path: `2019-10-12-hitcon/lost_key/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-12-hitcon/lost_key/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
