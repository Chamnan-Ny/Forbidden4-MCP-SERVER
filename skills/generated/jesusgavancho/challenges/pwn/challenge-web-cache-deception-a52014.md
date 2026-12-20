---
id: challenge-web-cache-deception-a52014
name: web cache deception
description: Fist of all, we need to find pages that contain sensitive data to steal. For example, User profile page API key settings page If the response contains these secret information, it’s worth to try the web cache deception. Our goal is to steal victim’s information by abusing the cache.
category: pwn
triggers: [web cache deception, general, unknown, web, cache, deception]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-8372e30d64e5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# web cache deception

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-8372e30d64e5.json` (`TECH-90709332957B9904`)
**Source validation:** `imported`

## When to use

- web cache deception
- general
- Unknown

## Steps

### 1. Guide Victims to Send Request for Storing Data in the Cache

To steal victims sensitive information, we have to guide victims to send request to /api/xxx.js or other path for storing their data. There are several ways to achieve this: XSS CSRF Phishing In the techniques above, we can craft malicious code to make victims to send request to arbitrary path. Please note that we must not specify the path that we've already sent (e.g. "/profile/api/abc.js" as above) because the response of the path is served from the cache storing our sensitive information, so

```bash
document.location="https://vulnerable.com/api/xxx.js"
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
