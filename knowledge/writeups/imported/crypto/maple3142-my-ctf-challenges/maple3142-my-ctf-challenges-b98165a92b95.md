# Baby Side Channel Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7F9E01FA400890A`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2024/Baby Side Channel Attack/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20Side%20Channel%20Attack/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AIS 3 EOF 2024
**Difficulty:** 

## Description

I implemented a simple RSA encryption & decryption routine in Python and used the trace module to debug it. I hope it doesn't leak any important info.

## Concept

I implemented a simple RSA encryption & decryption routine in Python and used the trace module to debug it. I hope it doesn't leak any important info.

## Objective

Reproduce the documented solution for Baby Side Channel Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, gmpy2, sage

## Phases

### exploitation: Solution

直接看 trace.txt 可發現它有紀錄每一行的執行過程，因此可以判斷 powmod 中的 r = r * a % c 那行有沒有執行到就能得出 $e$ 和 $d$。 求 $n$ 的話其實就用 RSA 的同餘公式寫一下就能得到了: $$ \<REDACTED_FLAG> a^e \equiv (e^d)^e \equiv e \pmod{n} &\rightarrow n | a^e - e \\\\ b \equiv d^e \pmod{n} &\rightarrow n | b - d^e \<REDACTED_FLAG> $$ 這邊之所以不用 $e^d-a$ 的原因是 $d$ 太大了，在不知道 $n$ 的情況下是沒辦法算的 不過如果真的要用這個也不是不行，就是取 $kn=b-d^e$ 作為一個 $n$ 的倍數，然後算 $e^d-a \mod{kn}$，然後用得到的數做 gcd 就能得到 $n$。 然後做 gcd 就能得到 $n$。不過因為這題 $e=65537$，用 python int 會太慢，要用底層呼叫 GMP 的 gmpy2 或是 sagemath 才行。

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2024/Baby Side Channel Attack/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20Side%20Channel%20Attack/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
