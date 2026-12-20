---
id: challenge-web-cache-poisoning-971bce
name: web cache poisoning
description: If the website reflects our arbitrary path in the result such as below. We may try XSS as below. If we use Burp Repeater to send the request above, the URL won't be normalized so leads the reflected XSS. Then the cache will be poisoned. In this state, if you ask the victim to visit this URL, they will see this cached result. In other words, the reflected XSS is performed despite URL normalization in the victim's web browsers.
category: pwn
triggers: [web cache poisoning, general, unknown, web, cache, poisoning]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-940bf79d9a11
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# web cache poisoning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-940bf79d9a11.json` (`TECH-5A1A2CE985442941`)
**Source validation:** `imported`

## When to use

- web cache poisoning
- general
- Unknown

## Steps

### 1. Reflected XSS with Cache Poisoning

If the website reflects our arbitrary path in the result such as below. We may try XSS as below. If we use Burp Repeater to send the request above, the URL won't be normalized so leads the reflected XSS. Then the cache will be poisoned. In this state, if you ask the victim to visit this URL, they will see this cached result. In other words, the reflected XSS is performed despite URL normalization in the victim's web browsers.

```bash
https://example.com/xyz

# Output in the 404 page
Page not found: /xyz
```

### 2. Reflected XSS with Cache Poisoning (command 2)

If the website reflects our arbitrary path in the result such as below. We may try XSS as below. If we use Burp Repeater to send the request above, the URL won't be normalized so leads the reflected XSS. Then the cache will be poisoned. In this state, if you ask the victim to visit this URL, they will see this cached result. In other words, the reflected XSS is performed despite URL normalization in the victim's web browsers.

```bash
https://example.com/xyzalert(1)
```

### 3. Meta Tag CSP Overriding

If the website sets CSP (Content-Security-Policy) using meta tag, we can override this CSP settings by cache poisoning, then we can bypass CSP and may cause other attacks.

**Expected:** GET /?id=2 HTTP/1.1 Host: victim.com X-Forwarded-Host: victim.com"> ... HTTP/1.1 200 OK Cache-Control: public, no-cache ...

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
