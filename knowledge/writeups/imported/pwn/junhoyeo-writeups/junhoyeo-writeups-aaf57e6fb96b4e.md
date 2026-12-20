# TRUST CTF - 준호,학원끝났다.결국,떡락했다.(27st, 656) - RSA2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44107891BFE272D8`
> Repository: junhoyeo/WriteUps
> Original path: CTF-2019/TRUST/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/TRUST/README.md#easy-taebo
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

RSA 암호문 : 1649729212658550722856763813613372 암호화에 사용된 소수 1 : 36465956589847261 암호화에 사용된 소수 2 : 46496464168468673 복호화 키 : 1275312736838027047985273062147003 플래그 형식:<REDACTED_FLAG> Author : 생선스프

## Concept

RSA 암호문 : 1649729212658550722856763813613372 암호화에 사용된 소수 1 : 36465956589847261 암호화에 사용된 소수 2 : 46496464168468673 복호화 키 : 1275312736838027047985273062147003 플래그 형식:<REDACTED_FLAG> Author : 생선스프

## Objective

Apply the documented Easy Taebo technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- TRUST CTF에서도 태.보.해. Author : st4nw(조정훈)
- Easy Taebo
- RSA 암호문 : 1649729212658550722856763813613372 암호화에 사용된 소수 1 : 36465956589847261 암호화에 사용된 소수 2 : 46496464168468673 복호화 키 : 1275312736838027047985273062147003 플래그 형식:<REDACTED_FLAG> A
- RSA1
- RSA 암호문 : 13879401797921631708823198002 암호화에 사용된 두 소수의 곱 : 443961743055319980564015263729 암호화키 : 34873453193 플래그 형식 : <REDACTED_FLAG> Author : 생선스프
- RSA2

## Tools

pwntools, gmpy2

## Phases

### analysis: Recognize RSA2

RSA 암호문 : 13879401797921631708823198002 암호화에 사용된 두 소수의 곱 : 443961743055319980564015263729 암호화키 : 34873453193 플래그 형식 : <REDACTED_FLAG> Author : 생선스프

### exploitation: RSA2

Apply the documented rsa2 technique with challenge-specific parameters and inspect the result.

```py
from textwrap import wrap
from gmpy2 import mpz

c = 13879401797921631708823198002
n = 443961743055319980564015263729

d = 34873453193
m = pow(mpz(c), d, n)
print m

print ''.join([chr(int(i)) for i in wrap(str(m), 2)])
# L`B^:41!=NMV:8
```

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `CTF-2019/TRUST/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/TRUST/README.md#easy-taebo
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/TRUST/README.md
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/TRUST/README.md#rsa1
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2019/TRUST/README.md#rsa2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
