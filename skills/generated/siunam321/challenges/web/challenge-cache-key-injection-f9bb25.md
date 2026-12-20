---
id: challenge-cache-key-injection-f9bb25
name: Cache key injection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Cache key injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [cache key injection, xss, unknown, cache, key, injection]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-15fe1329a753
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cache key injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-15fe1329a753.json` (`TECH-4B6E51756AF2472F`)
**Source validation:** `imported`

## When to use

- Cache key injection
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a

```bash
document.cookie = 'lang=en';
```

**Expected:** [...] ... Access-Control-Allow-Origin: x [...] Content-Length: 8 alert(1)

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a Documented artifact: '/>alert(1)

**Expected:** [...] ... Access-Control-Allow-Origin: x [...] Content-Length: 8 alert(1)

### 3. Exploitation (command 3)

Home page: Burp Suite HTTP history: When we go to /, if we're not authenticated, we'll redirected to /login with parameter lang=en. Also, the /login/'s parameter lang doesn't allow to be cached. Moreover, the Vary header is set to Origin. The Vary header specifies a list of additional headers that should be treated as part of the cache key even if they are normally unkeyed. Hence, in this case, the Origin header is keyed. View source page: As you can see, it has a canonical element, and loaded a

```bash
/login?lang=en?utm_content=test
```

**Expected:** [...] ... Access-Control-Allow-Origin: x [...] Content-Length: 8 alert(1)

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
