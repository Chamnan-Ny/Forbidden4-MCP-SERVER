# Popcnt Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40B84C65896B899F`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Popcnt Oracle/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

원본 서버 코드에서 임의 암호문 복호 결과의 비트 개수가 노출됨을 확인했다. 기존 질의 전략과 공개키 검증 절차를 최종 솔버에 보존했다.

## Concept

원본 서버 코드에서 임의 암호문 복호 결과의 비트 개수가 노출됨을 확인했다. 기존 질의 전략과 공개키 검증 절차를 최종 솔버에 보존했다.

## Objective

Reproduce the documented solution for Popcnt Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python

## Phases

### analysis: 핵심 분석

암호문에 선택한 값의 공개키 암호화를 곱하면 평문에 그 값을 곱한 결과의 해밍 가중치를 얻는다. 역원 기반 반감과 보완 질의로 비트를 결정하고, 동률인 경우 추가 배수 질의로 모호성을 해소한다.

**Expected:** Oracle: HW(m)
RSA transform: c' = c * a^e mod n -> HW(a*m mod n)
Bit recovery: inverse halving + complement query
Ambiguity recovery: query 3*m
Verification: pow(m, e, n) == c

### analysis: 풀이 및 재현

../solve.py는 ../instance.json에서 TCP 주소를 불러와 평문을 복원하고 공개 RSA 식으로 확인한 다음 제출한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Popcnt Oracle/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
