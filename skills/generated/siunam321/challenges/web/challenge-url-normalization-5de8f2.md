---
id: challenge-url-normalization-5de8f2
name: URL normalization
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL normalization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [url normalization, xss, unknown, url, normalization]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-3ea2b3d68c60
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# URL normalization

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3ea2b3d68c60.json` (`TECH-38F20A098AC20973`)
**Source validation:** `imported`

## When to use

- URL normalization
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Let's try to go to an non-existence path: As you can see, our provided path is reflected to the web page! Let's try to inject an XSS payload: Hmm... It doesn't work, as the payload is URL encoded... This is because modern browsers typically URL-encode the necessary characters when sending the request, and the server doesn't decode them. The response that the intended victim rece Documented artifact: /doesnt-existalert(1)

**Expected:** we see that the web application is using caches to cache the web content.

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Let's try to go to an non-existence path: As you can see, our provided path is reflected to the web page! Let's try to inject an XSS payload: Hmm... It doesn't work, as the payload is URL encoded... This is because modern browsers typically URL-encode the necessary characters when sending the request, and the server doesn't decode them. The response that the intended victim rece Documented artifact: GET /doesnt-existalert(1) GET /doesnt-exist%3C/p%3E%3Cscript%3Ealert(1)%3C/script%3E

**Expected:** we see that the web application is using caches to cache the web content.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
