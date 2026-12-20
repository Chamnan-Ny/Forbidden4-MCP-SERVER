---
id: challenge-rogue-one-e0d521
name: Rogue One
description: Overall difficulty for me: Very easy In this challenge, we can start a docker instance:
category: web
triggers: [rogue one, general, guidepoint security oct 27 2022, rogue, one]
tools: [python, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-417da024631a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Rogue One

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-417da024631a.json` (`TECH-359AA3A500AD0B43`)
**Source validation:** `imported`

## When to use

- Rogue One
- general
- GuidePoint Security Oct 27 2022

## Steps

### 1. Find the flag

Home page: When we click the Begin here, it'll generate a random string: Too slow... Alright then, I'll write a python script to solve this: Output: We got the flag!

```python
#!/usr/bin/env python3

import requests

url = 'http://{target_ip}:38125/number/'

s = requests.Session()

r = s.get(url)
number = r.text

result = s.get(url + '?answer=' + number)
print(result.text)
```

### 2. Find the flag (command 2)

Home page: When we click the Begin here, it'll generate a random string: Too slow... Alright then, I'll write a python script to solve this: Output: We got the flag! Documented artifact: ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Rogue-One] └─# python3 solve.py <REDACTED_FLAG>

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
