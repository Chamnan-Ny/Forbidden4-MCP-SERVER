# wasteful

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95BB6717AB468AC3`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/wasteful/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/wasteful/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

I am going to make RSA encryption more time-consuming for no reason :P

## Concept

I am going to make RSA encryption more time-consuming for no reason :P

## Objective

Reproduce the documented solution for wasteful and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sage

## Phases

### exploitation: Solution

solve.sage Denote e_fast as $e' \approx 2^{1024}$, then e_slow $e=e'+t(p-1)(q-1)$ where $t$ is a $2048/3 \approx 682$ bits prime. First we can notice that $(p-1)(q-1) \approx n$, so we can get $t$ by computing $\<REDACTED_FLAG>(e/n)$. Since $t-e \equiv t(p+q)-e' \pmod{n}$, we can get an approximation of $p+q$ by $(t-e\mod{n})/t$. Using $(p+q)^2-4n=(p-q)^2$ we can get an approximation of $p-q$ and thus $p,q$. Note that the error is approximately $\log_2(e'/t) \approx 342$ bits, which is l

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/wasteful/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/wasteful/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
