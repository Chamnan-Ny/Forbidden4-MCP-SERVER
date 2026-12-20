# Hokan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-314561D042249B21`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Hokan/writeup/ko.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/writeup/ko.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

희소 다항식 평가 오라클의 출력만으로 지수, 계수 관계, 모듈러스를 복원하는 암호 문제다.

## Concept

희소 다항식 평가 오라클의 출력만으로 지수, 계수 관계, 모듈러스를 복원하는 암호 문제다.

## Objective

Reproduce the documented solution for Hokan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 핵심 분석
- 풀이 및 재현
- 결과

## Tools

python, sage

## Phases

### analysis: 핵심 분석

고정된 점에서 얻은 여러 평가값 사이의 작은 정수 관계를 격자 축약으로 찾는다. 관계식에서 단항식 지수와 계수비를 복구한 뒤, 행렬식들의 최대공약수로 숨은 모듈러스를 결정한다.

**Expected:** Artifact: hokan.tar.gz
Model: sparse polynomial over 11 variables, total degree  exponent vectors -> coefficient ratios -> GCD of minors -> modulus

### analysis: 풀이 및 재현

../solve.py는 ../instance.json의 TCP 주소를 읽고 질의, 복구, 정답 제출을 한 번에 수행한다. 서비스가 새 인스턴스로 교체되면 인스턴스 파일만 갱신한다.

```bash
python solve.py
```

### analysis: 결과

원본 풀이에서 검증된 결과를 루트의 flag와 대조했다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Hokan/writeup/ko.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/writeup/ko.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
