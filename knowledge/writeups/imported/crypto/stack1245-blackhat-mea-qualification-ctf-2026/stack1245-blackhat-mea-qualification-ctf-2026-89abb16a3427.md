# Hokan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ECFE7F93E2F6C740`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Hokan/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

11변수·차수 11 이하의 5항 희소 다항식을 8회만 평가할 수 있다. 값이 작은 8개 점을 고른 뒤 출력의 짧은 정수 선형관계를 LLL로 찾으면 단항식 705,432개를 정확한 5개 항으로 걸러낼 수 있다.

## Concept

11변수·차수 11 이하의 5항 희소 다항식을 8회만 평가할 수 있다. 값이 작은 8개 점을 고른 뒤 출력의 짧은 정수 선형관계를 LLL로 찾으면 단항식 705,432개를 정확한 5개 항으로 걸러낼 수 있다.

## Objective

Reproduce the documented solution for Hokan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. 8개 질의에서 단항식 지수 복원
- 2. 법과 계수 복원

## Tools

python, docker, sage

## Phases

### analysis: 1. 8개 질의에서 단항식 지수 복원

고정 질의점의 각 좌표를 1, 2, 3 중 하나로 골랐다. 실제 단항식들을 m_j, 계수를 c_j, 질의 출력을 y_i라 하면 다음 식이 성립한다. M은 8 x 5이므로 정수 왼쪽 영공간의 차원은 3이다. 그 영공간의 벡터 w마다 w*y = k*p이고, 세 식에서 k를 소거하면 w*y = 0인 매우 짧은 정수관계 두 개를 얻는다. 출력 벡터의 정수 영공간을 LLL로 축약하면 이 두 벡터가 다른 관계보다 확연히 짧게 나타난다. 사용한 8개 질의점은 차수 11 이하의 모든 11변수 단항식에 대해 서로 다른 평가 서명을 만든다. 따라서 모든 약한 조합 705,432개를 열거하고 두 관계를 모두 만족하는 평가 열만 남기면 실제 지수 벡터 5개가 정확히 복원된다.

**Expected:** M[i,j] = m_j(probe_i) <= 3^11
y = M c (mod p)

### analysis: 2. 법과 계수 복원

복원한 M에 출력 열 y를 붙인 8 x 6 행렬은 법 p에서 랭크가 5 이하이다. 모든 6 x 6 소행렬식의 최대공약수는 p와 작은 공통 인자만 포함한다. 질의점에서 생긴 2, 3의 거듭제곱 인자를 제거해 p를 얻고, 유한체에서 M c = y를 풀어 다섯 계수를 복원했다. 전체 자동화는 solve.py가 TCP 질의와 제출을 담당하고 recover.sage가 LLL, 후보 열거, 법·계수 복원을 담당한다. SageMath 10.9 Docker 이미지로 실행한 실제 결과는 다음과 같았다.

```bash
.\.venv\Scripts\python.exe .\crypto\Hokan\solve.py
```

**Expected:** [+] query 8/8
[+] collected all eight oracle outputs
[+] recovered 5 terms and the modulus
[+] flag: <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Hokan/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
