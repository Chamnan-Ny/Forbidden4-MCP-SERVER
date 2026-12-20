# ECC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2DF4FE50260B71E`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2023/ECC/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/ECC/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** AIS 3 Pre Exam 2023
**Difficulty:** 

## Description

I rolled my own public-key encryption scheme using Elliptic-curve cryptography, but my friend said there is a critical implementation mistake that compromise the security. Can you find it?

## Concept

I rolled my own public-key encryption scheme using Elliptic-curve cryptography, but my friend said there is a critical implementation mistake that compromise the security. Can you find it?

## Objective

Reproduce the documented solution for ECC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

顯然 nonce 是一個未知的等差數列，為了方便把它記為 $k_i$ 符合 $k_i-k_{i-1}=d$ 為一定值。 如果要解密的話關鍵在於 s = nonce * pk 那個點，把 pk 記為 P 的話各個加密的 s 會是 $k_0 P, k_1 P, k_2 P, \cdots$。 利用等差數列的性質可得 $k_1 P - k_0 P = (k_1 - k_0)P = dP$，而在有了 $dP$ 之後我們就能算出任何 $k_i P$ 了，也就能推出之後的 s 了。 不過要達成這個的前提是要知道 $k_1 P, k_0 P$ 的值，這邊會利用到 Flag prefix 是 AIS3{ 的這個事實[^1]可以回推前面幾個 s 的 s.x，再利用 secp256k1 的等式用二次剩餘能算出對應的 s.y[^2]，也就能知道 $k_1 P, k_0 P$ 這兩個點了。 [^1]: 就算不知道 Flag prefix 的話也能爆 $256^2$ 種可能 [^2]: s.y 會有兩個可能，兩個都測試看看就好了

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2023/ECC/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/ECC/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
