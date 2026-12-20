# shamiko

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7F2244AE0344DBD`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/shamiko/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/shamiko/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

Recommended readings: https://en.wikipedia.org/wiki/Digital_Signature_Algorithm https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm

## Concept

Recommended readings: https://en.wikipedia.org/wiki/Digital_Signature_Algorithm https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm

## Objective

Reproduce the documented solution for shamiko and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

DSA 中只要知道一個 signature 的 $k$ 就能夠讓人還原 private key $x$，但是這邊的 $k$ 的生成方式表明了 $k$ 是 $m, x$ 的函數，在不知道 $x$ 的情況下令人無從下手。 解題關鍵在於 $H(x)$ 使用的是 sha1，而且在計算最初始的 $k$ 的時候是 $k_0=H(m||x)$。之後反覆 $k_{n+1}=k_n||H(k_n||x)$ 直到 $k$ 足夠長為止。 可見 $m$ 在計算的過程中只被使用了一次，使用已知的 SHA1 Collision 就能得到 $H(m_1)=H(m_2)$，然後利用 Merkle–Damgård 的性質可知 $H(m_1||x)=H(m_2||x)$，然後剩下反覆運算也還是會讓等式成立，因此就能有重複的 $k$ 產生。 儘管 server 限制了訊息的長度不可超過 512 bytes，這限制了你直接把整個 pdf 當作訊息傳給 server。但從這邊的圖片可以知道其實 collision 的是 pdf 的前 320 bytes 而已，因此將兩個 pdf 的前 320 bytes 作為 $m_1, m_

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/shamiko/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/shamiko/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
