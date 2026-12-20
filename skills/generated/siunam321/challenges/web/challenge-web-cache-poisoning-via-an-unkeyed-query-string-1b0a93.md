---
id: challenge-web-cache-poisoning-via-an-unkeyed-query-string-1b0a93
name: Web cache poisoning via an unkeyed query string
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via an unkeyed query string! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning via an unkeyed query string, xss, unknown, web, cache, poisoning, unkeyed, query, string]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-28385102e620
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning via an unkeyed query string

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-28385102e620.json` (`TECH-53DEE02F5A72600C`)
**Source validation:** `imported`

## When to use

- Web cache poisoning via an unkeyed query string
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: As you can see, it has a canonical element, which pointing to a domain. It seems the href attribute is dynamically generated? Now, we can try to find that cache key flaw. Generally speaking, websites take most of their input from the URL path and the query string. As a result, this is a well-trodden attack surface for various hacking techniques. However, as the

**Expected:** [...] [...]

### 2. Identify an exploitable gadget

Now, we can try to exploit the canonical element! When we get a cache miss, our injected parameter is reflected to the href attribute in the canonical element: When removed the parameter after getting cached, the GET parameter is still there: Armed with above information, we can try to inject an XSS payload by escaping the element, and poison the cache: Note: You need to remove the cache buster. Now, when we visit the home page: It triggers the XSS payload! Documented artifact: ?payload='>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
