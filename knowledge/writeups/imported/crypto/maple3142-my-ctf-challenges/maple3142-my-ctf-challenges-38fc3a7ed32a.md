# prsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45961AD7AE3AE9F6`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2025/prsa/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202025/prsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AIS 3 EOF 2025
**Difficulty:** 

## Description

Hybrid public key cryptosystem based on RSA and Paillier

## Concept

Hybrid public key cryptosystem based on RSA and Paillier

## Objective

Reproduce the documented solution for prsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

首先是要先找方法求 $n$，因為這題沒直接把 $n$ 給你。我的方法是利用 paillier decrypt 相當於取 log 的性質，所以可得以下等式在 $\mod{n}$ 下成立： $$ \text{p2r}(x^2)=(\log{x^2})^e=2^e (\log{x})^e=2^e \text{p2r}(x) $$ 因此把等式左右相減得 $n$ 的倍數，取多個值後取 gcd 即可得到 $n$。 再來是找方法解出 flag，這部分的關鍵是利用 paillier 的 additive homomorphic 性質能讓我們得到 $(x+k)^e$ (k 是已知的任意值)，結合原本有的 $x^e$ 就變成了 Franklin-Reiter related message 的問題。也就是只要把兩個寫成多項式求 gcd 即可。 由於這題的 $e=65537$ 用一般的 gcd 要花不少時間，會需要改使用 Half-GCD 來計算會快很多。 我的 solver 在 solve.py。

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2025/prsa/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202025/prsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
