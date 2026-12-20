---
id: 2-4st-9500-power-of-guessing
name: 제 2회 로그콘 - 프라푸치노좋아근데비싸. (4st, 9500) - power of guessing
description: 일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.
category: crypto
triggers: [general, crypto, power, guessing]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: junhoyeo-writeups-5dd87b6a76ac9a
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# 제 2회 로그콘 - 프라푸치노좋아근데비싸. (4st, 9500) - power of guessing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `junhoyeo-writeups-5dd87b6a76ac9a.json` (`TECH-B634CC079BA4FACF`)
**Source validation:** `tested`

## When to use

- 달수가 잘못했네
- general
- crypto

## Steps

### 1. Recognize power of guessing

일정 key로 XOR된 문자열이 나오는데, 플래그의 앞글자가 T니까 먼저 이걸로 key를 알아낸다.

### 2. power of guessing

Apply the documented power of guessing technique with challenge-specific parameters and inspect the result.

```python
s = 'Crvz[xplnxbHverHvzvm~ypHpbrddre66j'
for i in range(256):
    if ord(s[0]) ^ i == ord('T'):
        print(i) # 23
```

### 3. power of guessing (implementation 2)

Apply the documented power of guessing technique with challenge-specific parameters and inspect the result.

```python
flag = ''.join([chr(ord(c) ^ 23) for c in s])
print(flag)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
