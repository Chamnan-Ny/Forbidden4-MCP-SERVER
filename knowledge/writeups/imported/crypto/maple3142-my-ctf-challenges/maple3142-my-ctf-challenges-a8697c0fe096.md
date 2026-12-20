# 65537

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C49FB6B13A68650`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2026/65537/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202026/65537/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AIS 3 EOF 2026
**Difficulty:** 

## Description

https://www.youtube.com/watch?v=sdG5pvtXpuI

## Concept

https://www.youtube.com/watch?v=sdG5pvtXpuI

## Objective

Reproduce the documented solution for 65537 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

題目給了 $c_i \equiv m^{f(x_i)} \pmod{n}$ 但沒給 RSA 的 $n$，所以要找方法還原 $n$。首先可以先找出一些 $y_i=f(x_i)$ 的一些線性關係，也就是 $\vec{v} \cdot \vec{y} = 0$，這部分可以用 vandermonde matrix 的 kernel 或差分 (finite difference) 來做，反正都會得到一組 basis B 與 $\vec{y}$ 垂直。 要求 $n$，只需要拿 $c_i$ 以 $\vec{v}$ 當作 exponent 做乘法就能找到一個 mod n 為 1 的數，但因為這些乘法都在整數下做的，所以 $\vec{v}$ 中的數不能太大，所以可以先對 basis B 做 LLL 然後找前兩個短的向量來求，然後 gcd 即可得到 $n$ (或 n 的小倍數)。 之後直接插值 (lagrange 或 vandermonde matrix inverse) 就能得到 $t_i \equiv m^{a_i} \pmod{n}$，其中 $a_i$ 是 $f(i)$ 的係數，符合 $0 \leq

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2026/65537/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202026/65537/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
