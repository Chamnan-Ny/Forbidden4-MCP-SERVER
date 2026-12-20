# Baby ECDLP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-824CDC32087AAC74`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 EOF 2024/Baby ECDLP/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20ECDLP/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** AIS 3 EOF 2024
**Difficulty:** 

## Description

A simple and straightforward ECDLP challenge!

## Concept

A simple and straightforward ECDLP challenge!

## Objective

Reproduce the documented solution for Baby ECDLP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

可知 $a, b$ 中 $b$ 是 $n$ 的倍數，然後和曲線上一點 $C$ 結合可以用 gcd 求出 $n$。然後就得到了二元未知數的方程式，直接聯立求解即可得 $p,q$。 然後考慮 $E(\mathbb{F}_p)$ 的話可發現它的 embedding degree 只有 2，也就是 $\# E(\mathbb{F}_p) | (p^2 - 1)$，所以可以用 MOV Attack 把它變成 $\mathbb{F}_{p^2}$ 上的 DLP，然後發現說 $p+1$ 相當的 smooth，所以直接套 Pohlig-Hellman 就可以解出 $x_\<REDACTED_FLAG> \mod \operatorname{ord}(G_p)$。用相同方法套用在 $q$ 上也能成，然後 CRT 合併就得到 flag。 另外是因為我造 $p,q$ 的時候有點選太 smooth 的數了，所以直接用 Pohlig-Hellman 解 ECDLP 也可行。應該說大部分人都是這樣解的。 最後是 $\# E(\mathbb{F}_p) = p + 1$ 這個其實不是巧合，而是因為 $E$ 在 $\mathb

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 EOF 2024/Baby ECDLP/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20EOF%202024/Baby%20ECDLP/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
