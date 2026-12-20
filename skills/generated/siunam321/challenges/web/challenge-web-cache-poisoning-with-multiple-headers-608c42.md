---
id: challenge-web-cache-poisoning-with-multiple-headers-608c42
name: Web cache poisoning with multiple headers
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with multiple headers! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning with multiple headers, general, unknown, web, cache, poisoning, multiple, headers]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-d60d87245cb6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning with multiple headers

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d60d87245cb6.json` (`TECH-52C6E5DC1F10BB6B`)
**Source validation:** `imported`

## When to use

- Web cache poisoning with multiple headers
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi Documented artifact:

**Expected:** we see that the web application is using caches to cache the web content.

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi

```bash
document.write('');
```

**Expected:** we see that the web application is using caches to cache the web content.

### 3. Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: In here, we see there is a JavaScript file is loaded: Which is a document.write sink (Dangerous function) that writes an element to the web page. Now, what if I change the scheme from HTTPS to HTTP? To do so, we could use a HTTP header called X-Forwarded-Scheme: As you can see, we're redirecting to HTTPS scheme. So, the web application enforced a secure communi

```bash
document.write('alert(document.cookie)');
```

**Expected:** we see that the web application is using caches to cache the web content.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
