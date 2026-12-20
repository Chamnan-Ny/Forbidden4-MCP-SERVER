# noisy crc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1A2832C7B1073FC`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: crypto/noisy-crc/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/crypto/noisy-crc/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

All the operators below is done in PolynomialRing(GF(2)). Every time we choose a polynomial f, we essentially get 3 candidates on the value of secret % f. A naive solution would be querying 32 times and bruteforce all 3^32 possibilities using Chinese Remainder Theorem. This should be slow and impractical, but it can be optimized if we utilize the structure of all these possbile solutions. Let our query be $f_1, f_2, ... f_n$. The CRT tell us that the solution to $$F \equiv c_i \pmod{f_i}$$ is $$F = \sum c_i A_i$$ where $f_1f_2\cdots f_{i-1}f_{i+1}\cdots f_n | A_i$, and $A_i \equiv 1 \pmod{f_i}$. Since we have 3 candidate $c_i$, let's say $c_{i, 1}, c_{i, 2}, c_{i, 3}$, the secret has the for

## Concept

All the operators below is done in PolynomialRing(GF(2)). Every time we choose a polynomial f, we essentially get 3 candidates on the value of secret % f. A naive solution would be querying 32 times and bruteforce all 3^32 possibilities using Chinese Remainder Theorem. This should be slow and impractical, but it can be optimized if we utilize the structure of all these possbile solutions. Let our query be $f_1, f_2, ... f_n$. The CRT tell us that the solution to $$F \equiv c_i \pmod{f_i}$$ is $$F = \sum c_i A_i$$ where $f_1f_2\cdots f_{i-1}f_{i+1}\cdots f_n | A_i$, and $A_i \equiv 1 \pmod{f_i}$. Since we have 3 candidate $c_i$, let's say $c_{i, 1}, c_{i, 2}, c_{i, 3}$, the secret has the for

## Objective

Reproduce the documented solution for noisy crc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Suboptimal solutions

## Phases

### exploitation: Solution

All the operators below is done in PolynomialRing(GF(2)). Every time we choose a polynomial f, we essentially get 3 candidates on the value of secret % f. A naive solution would be querying 32 times and bruteforce all 3^32 possibilities using Chinese Remainder Theorem. This should be slow and impractical, but it can be optimized if we utilize the structure of all these possbile solutions. Let our query be $f_1, f_2, ... f_n$. The CRT tell us that the solution to $$F \equiv c_i \pmod{f_i}$$ is $$

### exploitation: Suboptimal solutions

I'm aware of solution using meet in the middle, but that solution has the same spirit of mine, and given that this is not an algorithm competition, I'll let them pass.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `crypto/noisy-crc/solution/README.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/crypto/noisy-crc/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
