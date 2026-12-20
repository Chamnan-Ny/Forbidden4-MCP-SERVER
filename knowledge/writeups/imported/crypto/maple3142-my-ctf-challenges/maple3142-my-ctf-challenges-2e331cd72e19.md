# Baby XOR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-083D2D9AFF89EB41`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2024/Baby XOR/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20XOR/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** AIS 3 EOF 2024
**Difficulty:** 

## Description

1. 記 out = xorrrr(mods)，可以發現 out[i]^S == mods[i] 2. 把 S 表示成 48 個未知的 s[i]，每個都是 0 or 1 3. xor 在這個情況下可以變成 linear equation，然後在 GF(3) 下會得到一堆 lhs = 1 or lhs = 2 的等式 4. (lhs-1)(lhs-2)=0，然後 linearization 之後可以用高斯消去法求 s[i] 5. 得到 mods 6. 用 CRT 構造 lattice LLL -> secret LLL 的部分可參考 A or B。

## Concept

1. 記 out = xorrrr(mods)，可以發現 out[i]^S == mods[i] 2. 把 S 表示成 48 個未知的 s[i]，每個都是 0 or 1 3. xor 在這個情況下可以變成 linear equation，然後在 GF(3) 下會得到一堆 lhs = 1 or lhs = 2 的等式 4. (lhs-1)(lhs-2)=0，然後 linearization 之後可以用高斯消去法求 s[i] 5. 得到 mods 6. 用 CRT 構造 lattice LLL -> secret LLL 的部分可參考 A or B。

## Objective

Reproduce the documented solution for Baby XOR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. 記 out = xorrrr(mods)，可以發現 out[i]^S == mods[i] 2. 把 S 表示成 48 個未知的 s[i]，每個都是 0 or 1 3. xor 在這個情況下可以變成 linear equation，然後在 GF(3) 下會得到一堆 lhs = 1 or lhs = 2 的等式 4. (lhs-1)(lhs-2)=0，然後 linearization 之後可以用高斯消去法求 s[i] 5. 得到 mods 6. 用 CRT 構造 lattice LLL -> secret LLL 的部分可參考 A or B。

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2024/Baby XOR/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20XOR/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
