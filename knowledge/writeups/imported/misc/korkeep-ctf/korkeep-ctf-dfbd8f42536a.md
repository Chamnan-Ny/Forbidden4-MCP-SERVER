# random test

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DC5ED38AE9F5428`
> Repository: korkeep/CTF
> Original path: level1/random-test/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/random-test/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 설명: 서버가 시작할 때 4자리 영소문자+숫자 랜덤 문자열(rand_str)과 100~200 사이 랜덤 숫자(rand_num)를 생성합니다. locker_num과 password를 입력받아 둘 다 일치하면 flag를 출력하는 웹 문제입니다.

## Concept

문제 설명: 서버가 시작할 때 4자리 영소문자+숫자 랜덤 문자열(rand_str)과 100~200 사이 랜덤 숫자(rand_num)를 생성합니다. locker_num과 password를 입력받아 둘 다 일치하면 flag를 출력하는 웹 문제입니다.

## Objective

Reproduce the documented solution for random test and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 취약점: Prefix Oracle (정보 누출)

## Tools

python

## Phases

### analysis: **취약점: Prefix Oracle (정보 누출)**

locker_num이 rand_str의 접두사(prefix)와 일치하는지 여부를 응답("Good" vs "Wrong!")으로 그대로 알려줍니다. 이로 인해 전수조사 대신, 한 글자씩 순차적으로 확정하는 방식으로 rand_str을 알아낼 수 있습니다. 완전탐색: 36⁴ ≈ 1,679,616회 Prefix Oracle 이용: 최대 4 × 36 = 144회로 축소 rand_num은 100~200(101가지)으로 범위가 작아 그냥 순차 brute force로 충분합니다.

```python
if locker_num != "" and rand_str[0:len(locker_num)] == locker_num:
    if locker_num == rand_str and password == str(rand_num):
        return render_template("index.html", result = "FLAG:" + FLAG)
    return render_template("index.html", result = "Good")
else:
    return render_template("index.html", result = "Wrong!")
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/random-test/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/random-test/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
