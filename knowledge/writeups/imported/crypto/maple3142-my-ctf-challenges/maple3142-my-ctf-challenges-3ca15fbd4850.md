# zkdlp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86CF5C7D5F7E84EC`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2025/zkdlp/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202025/zkdlp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** AIS 3 EOF 2025
**Difficulty:** 

## Description

Just solve the DLP and prove it to me with ZKP

## Concept

Just solve the DLP and prove it to me with ZKP

## Objective

Reproduce the documented solution for zkdlp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

顯然直接求解 DLP 是不可能的，所以問題一定出在 protocol 的實作上。這邊的問題在於 verifier 給的 challenge $c$ 是用 random.randrange(q) 生成的，來自 Python 的 MT19937 所以有可能可以預測出 $c$ 的值。 而在這個 protocol 中 $c$ 如果可以被 prover 在傳送 $t$ (commitment) 之前預測出來的話會出問題，因為此時 prover 就能選定任意的 $s$ 然後求 $t=g^s y^{-c}$ 傳送過去，然後讓 verifier 成功接受。 因此這題的目標就是要利用 random.randrange(q) 去回推整個 MT19937。求解 MT19937 實質上就只是解一個 $\mathbb{F}_2$ 下的線性方程組 $Ax=b$ 而已。這邊我是利用我之前寫的一個 library gf2bv 來處理，具體方法可以參考那裡面提供的 examples 而已。 這題主要的困難點是在於 random.randrange(q) 實際上是透過 random.getrandbits(q.bit_l

**Expected:** output stream 的哪個位置。 我這邊的做法是先假設前 $k=10$ 次 random.

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2025/zkdlp/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202025/zkdlp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
