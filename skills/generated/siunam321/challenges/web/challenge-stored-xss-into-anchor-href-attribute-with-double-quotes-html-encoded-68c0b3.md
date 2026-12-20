---
id: challenge-stored-xss-into-anchor-href-attribute-with-double-quotes-html-encoded-68c0b3
name: Stored XSS into anchor href attribute with double quotes HTML-encoded
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into anchor href attribute with double quotes HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [stored xss into anchor href attribute with double quotes htm, xss, unknown, stored, anchor, href, attribute, double, quotes, html-encoded]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c3e45d635186
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Stored XSS into anchor href attribute with double quotes HTML-encoded

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c3e45d635186.json` (`TECH-D9AECEA9C04E7FAD`)
**Source validation:** `imported`

## When to use

- Stored XSS into anchor href attribute with double quotes HTML-encoded
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can view other posts: And we can leave some comments. Let's try to inject HTML code: View source page: As you can see, our <>" is HTML encoded. However, we can still inject JavaScript code in the tag's href attribute: In here, we're using the javascript pseudo-protocol to execute script. Let's try to exploit it: Boom, we successfully exploited stored XSS. Documented artifact: &quot;Test&quot;">&lt;h1&gt;"Test"&lt;/h1&gt; | 29 December 2022 &lt;h1&gt;"Test"&lt;/h1&gt;

### 2. Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave some comments. Let's try to inject HTML code: View source page: As you can see, our <>" is HTML encoded. However, we can still inject JavaScript code in the tag's href attribute: In here, we're using the javascript pseudo-protocol to execute script. Let's try to exploit it: Boom, we successfully exploited stored XSS.

```bash
javascript:alert(document.domain)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
