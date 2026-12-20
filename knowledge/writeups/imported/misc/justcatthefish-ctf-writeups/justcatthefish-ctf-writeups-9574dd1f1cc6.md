# Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DA1E2C971891A35`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-25-HITCON/Secret/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-25-HITCON/Secret/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 25 HITCON
**Difficulty:** 

## Description

Too many secrets ... secret-e35f5c21e032b74b1ab8110722c593847c2534cb.zip URLs Attachments

## Concept

Too many secrets ... secret-e35f5c21e032b74b1ab8110722c593847c2534cb.zip URLs Attachments

## Objective

Reproduce the documented solution for Secret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recovering `n
- Recovering `n` (command 2)
- Using LLL
- Using LLL (command 2)

## Tools

sage

## Phases

### exploitation: Recovering `n`

Because I'm given some numbers modulo n usually the way to reciver n is to find some equations that are equal to 0 mod n. If I calculate the value of such equation in integers I will get some multiplicity of n. Notice that this multiplicity must be not equal to 0, otherwise it's not helpful. Once you have some multiplicity of n, you can try iterating over it's divisors, but that might take too much time if the number is too big. The problem can be made much easier by finding multiple different m

Documented artifact:
Sum a_i == Sum b_i`

### exploitation: Recovering `n` (command 2)

Because I'm given some numbers modulo n usually the way to reciver n is to find some equations that are equal to 0 mod n. If I calculate the value of such equation in integers I will get some multiplicity of n. Notice that this multiplicity must be not equal to 0, otherwise it's not helpful. Once you have some multiplicity of n, you can try iterating over it's divisors, but that might take too much time if the number is too big. The problem can be made much easier by finding multiple different m

Documented artifact:
Sum a_i e_i == Sum b_i e_i`

### analysis: Using LLL

I want equations into matrix. With three ciphertexts it would look like this: Let's denote this matrix by M. If a_i, b_i is a solution to the problem I want to solve then I want absolute values of a_i and b_i to be small, and 0 also has a fairly small absolute value. I can therefore use LLL to find the solutions. To make sure that LLL won't find solutions where the last to values aren't 0 but some different small values e.g. 1, I must scale the last two columns of the matrix. I must scale these

Documented artifact:
Sum a_i - Sum b_i == 0

### analysis: Using LLL (command 2)

I want equations into matrix. With three ciphertexts it would look like this: Let's denote this matrix by M. If a_i, b_i is a solution to the problem I want to solve then I want absolute values of a_i and b_i to be small, and 0 also has a fairly small absolute value. I can therefore use LLL to find the solutions. To make sure that LLL won't find solutions where the last to values aren't 0 but some different small values e.g. 1, I must scale the last two columns of the matrix. I must scale these

Documented artifact:
Sum a_i e_i - Sum b_i e_i == 0

### analysis: Using LLL (command 3)

I want equations into matrix. With three ciphertexts it would look like this: Let's denote this matrix by M. If a_i, b_i is a solution to the problem I want to solve then I want absolute values of a_i and b_i to be small, and 0 also has a fairly small absolute value. I can therefore use LLL to find the solutions. To make sure that LLL won't find solutions where the last to values aren't 0 but some different small values e.g. 1, I must scale the last two columns of the matrix. I must scale these

Documented artifact:
1 0 0 0 0 0  1  e_0
0 1 0 0 0 0  1  e_1
0 0 1 0 0 0  1  e_2
0 0 0 1 0 0 -1 -e_0
0 0 0 0 1 0 -1 -e_1
0 0 0 0 0 1 -1 -e_2

### exploitation: Recovering the message

Once I know n this is almost the standard problem. I don't know p so I don't know what are the exponents. But dividing c_0 by c_1 cancels out p. I can therefore generate multiple different powers of m, with known exponents amd modulo the same n. From m^a (mod n) and m^b (mod n) I can calculate m^{gcd(a, b)} (mod n). Here's how it's done. Denote g := gcd(a, b), v := m^a (mod n), and u := m^b (mod n). By using extended euclidian algorithm (xgcd() in SageMath) I can find x and y, such that x*a + y*

Documented artifact:
c_0 / c_1 === m^{e_0 - e_1}  (mod n)

### exploitation: Recovering the message (command 2)

Once I know n this is almost the standard problem. I don't know p so I don't know what are the exponents. But dividing c_0 by c_1 cancels out p. I can therefore generate multiple different powers of m, with known exponents amd modulo the same n. From m^a (mod n) and m^b (mod n) I can calculate m^{gcd(a, b)} (mod n). Here's how it's done. Denote g := gcd(a, b), v := m^a (mod n), and u := m^b (mod n). By using extended euclidian algorithm (xgcd() in SageMath) I can find x and y, such that x*a + y*

Documented artifact:
v^x * w^y ===  (mod n)
m^{x*a} * m^{y*b} ===  (mod n)
m^{x*a + y*b} ===  (mod n)
m^g.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-25-HITCON/Secret/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-25-HITCON/Secret/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
