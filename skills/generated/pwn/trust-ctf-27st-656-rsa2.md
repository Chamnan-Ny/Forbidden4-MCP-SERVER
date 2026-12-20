---
id: trust-ctf-27st-656-rsa2
name: TRUST CTF - 준호,학원끝났다.결국,떡락했다.(27st, 656) - RSA2
description: RSA 암호문 : 1649729212658550722856763813613372 암호화에 사용된 소수 1 : 36465956589847261 암호화에 사용된 소수 2 : 46496464168468673 복호화 키 : 1275312736838027047985273062147003 플래그 형식:<REDACTED_FLAG> Author : 생선스프
category: pwn
triggers: [easy taebo, general, binary_exploitation, trust, ctf, rsa2]
tools: [pwntools]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: junhoyeo-writeups-aaf57e6fb96b4e
source_type: technique
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [gmpy2]
---
# TRUST CTF - 준호,학원끝났다.결국,떡락했다.(27st, 656) - RSA2

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `junhoyeo-writeups-aaf57e6fb96b4e.json` (`TECH-44107891BFE272D8`)
**Source validation:** `imported`

## When to use

- Easy Taebo
- general
- binary_exploitation

## Steps

### 1. Recognize RSA2

RSA 암호문 : 13879401797921631708823198002 암호화에 사용된 두 소수의 곱 : 443961743055319980564015263729 암호화키 : 34873453193 플래그 형식 : <REDACTED_FLAG> Author : 생선스프

### 2. RSA2

Apply the documented rsa2 technique with challenge-specific parameters and inspect the result.

```python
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

## Placeholders to review

`NMV`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
