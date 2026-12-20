# 제 2회 로그콘 - 프라푸치노좋아근데비싸. (4st, 9500) - power of guessing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B634CC079BA4FACF`
> Repository: junhoyeo/WriteUps
> Original path: CTF-2019/LOGCON/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/LOGCON/README.md#달수가-잘못했네
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.

## Concept

일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.

## Objective

Apply the documented power of guessing technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- 가연이가 바꾼 IP주소: 10011101.11110000.00001111.00100011
- 달수가 잘못했네
- 일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.
- power of guessing

## Phases

### analysis: Recognize power of guessing

일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.

### exploitation: power of guessing

Apply the documented power of guessing technique with challenge-specific parameters and inspect the result.

```py
s = 'Crvz[xplnxbHverHvzvm~ypHpbrddre66j'
for i in range(256):
    if ord(s[0]) ^ i == ord('T'):
        print(i) # 23
```

### analysis: power of guessing (implementation 2)

Apply the documented power of guessing technique with challenge-specific parameters and inspect the result.

```py
flag = ''.join([chr(ord(c) ^ 23) for c in s])
print(flag)
```

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `CTF-2019/LOGCON/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/LOGCON/README.md#달수가-잘못했네
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/LOGCON/README.md
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/LOGCON/README.md#power-of-guessing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
