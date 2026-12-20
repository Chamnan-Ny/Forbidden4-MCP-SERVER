# 64se64

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DF3C7BAE2C4F2D6`
> Repository: korkeep/CTF
> Original path: level1/64se64/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/64se64/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/872 "Welcome! 👋"을 출력하는 html 페이지입니다. 소스 코드를 확인하여 문제를 풀고 플래그를 획득하세요.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/872 "Welcome! 👋"을 출력하는 html 페이지입니다. 소스 코드를 확인하여 문제를 풀고 플래그를 획득하세요.

## Objective

Reproduce the documented solution for 64se64 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

1. html에 아래와 같은 value 숨겨져 있었음 2. 해당 내용을 Base64로 디코딩하면 결과는 다음과 같은 파이썬 코드 3. 파이썬 파일 실행 결과

Documented artifact:

### exploitation: Solve (command 2)

1. html에 아래와 같은 value 숨겨져 있었음 2. 해당 내용을 Base64로 디코딩하면 결과는 다음과 같은 파이썬 코드 3. 파이썬 파일 실행 결과

```py
#!/usr/bin/env python3
asc=[68, 72, 123, 98, 101, 48, 52, 54, 98, 55, 53, 50, 50, 97, 97, 50, 101, 50, 56, 102, 50, 55, 54, 101, 48, 99, 57, 49, 48, 53, 50, 49, 102, 50, 51, 97, 48, 53, 56, 55, 48, 48, 53, 97, 56, 51, 55, 55, 51, 55, 48, 97, 49, 49, 101, 53, 101, 52, 100, 99, 49, 53, 102, 98, 50, 97, 98, 125]
arr=[0 for i in range(68)]
for i in range(0,68):
    arr[i]=chr(asc[i])
flag=''.join(arr)
print(flag)
```

### exploitation: Solve (command 3)

1. html에 아래와 같은 value 숨겨져 있었음 2. 해당 내용을 Base64로 디코딩하면 결과는 다음과 같은 파이썬 코드 3. 파이썬 파일 실행 결과

```bash
python ./result.py
<REDACTED_FLAG>
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/64se64/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/64se64/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
