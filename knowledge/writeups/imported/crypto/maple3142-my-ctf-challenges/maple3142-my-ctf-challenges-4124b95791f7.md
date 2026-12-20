# Not Wiener

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B7492E0A7835EDE`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2023/Not Wiener/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Not%20Wiener/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AIS 3 Pre Exam 2023
**Difficulty:** 

## Description

I generated my RSA key pair in a way that it is absolutely not vulnerable to Wiener's attack.

## Concept

I generated my RSA key pair in a way that it is absolutely not vulnerable to Wiener's attack.

## Objective

Reproduce the documented solution for Not Wiener and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

列出 RSA $e,d$ 的等式可得: $$ ed \equiv e(\varphi(n)-D) \equiv -eD \equiv 1 \<REDACTED_FLAG> $$ 多引入一個未知數 $k$ 把 mod 拿掉可得另一等式: $$ eD=1+k\varphi(n) $$ 因為 $e$ 大致上和 $\varphi(n)$ 是同個大小的，所以 $k$ 的大小應該與 $D$ 差不多。 如果這題 $D$ 夠小的話因為 $$ \frac{-e}{n} \approx \frac{k}{D} $$ 這個等式是先拿 $n$ 去近似 $\varphi(n)=n-(p+q)+1$ 然後再左右同除 $nD$ 得到的 所以能用連分數展開算出 $D$，而這其實就是 Wiener's attack 的一個變種而已。 然而這題 $D$ 顯然不夠小 ($<\frac{1}{3}n^{1/4}$)，所以 Wiener's attack 不可用，不過還有個和 Wiener's attack 又還算有名的攻擊叫 Boneh-Durfee Attack，可對 $d<N^{0.292}$ 的情況下產生作用，所以在

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2023/Not Wiener/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Not%20Wiener/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
