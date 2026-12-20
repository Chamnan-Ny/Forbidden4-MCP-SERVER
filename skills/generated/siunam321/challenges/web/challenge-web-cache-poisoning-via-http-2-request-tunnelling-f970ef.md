---
id: challenge-web-cache-poisoning-via-http-2-request-tunnelling-f970ef
name: Web cache poisoning via HTTP/2 request tunnelling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via HTTP/2 request tunnelling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆
category: web
triggers: [web cache poisoning via http 2 request tunnelling, xss, unknown, web, cache, poisoning, http, request, tunnelling]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8cf8b095ff8a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning via HTTP/2 request tunnelling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8cf8b095ff8a.json` (`TECH-41D1AD66CF28CB5E`)
**Source validation:** `imported`

## When to use

- Web cache poisoning via HTTP/2 request tunnelling
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can try to send a HTTP/2 request to see the web application accept it or not: It accepts HTTP/2 requests. Then, we can try to smuggle an arbitrary header in the :path pseudo-header: As you can see, we still receive a normal response, which means we're able to inject arbitrary headers via the :path. Then, we can use the request tunnelling to perform web cache poisoning. First, change the request method to HEAD: Next, use the :path pseudo-header to tunnel a request for anoth

**Expected:** ┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:15:52(HKT)] └> python3 [...] >>> payload = 'alert(1)' >>> print(payload + 'A' * (8512 - len(payload))) alert(1)AAAAAAAAAAAAA[...]

### 2. Exploitation (command 2)

Home page: In here, we can try to send a HTTP/2 request to see the web application accept it or not: It accepts HTTP/2 requests. Then, we can try to smuggle an arbitrary header in the :path pseudo-header: As you can see, we still receive a normal response, which means we're able to inject arbitrary headers via the :path. Then, we can use the request tunnelling to perform web cache poisoning. First, change the request method to HEAD: Next, use the :path pseudo-header to tunnel a request for anoth

```bash
┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:11:04(HKT)]
└> python3 -c "print('A'*8512)"
AAA[...]
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Portswigger-Labs/HTTP-Request-Smuggling)-[2023.02.26|13:15:52(HKT)] └> python3 [...] >>> payload = 'alert(1)' >>> print(payload + 'A' * (8512 - len(payload))) alert(1)AAAAAAAAAAAAA[...]

## Placeholders to review

`HKT`, `AAA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
