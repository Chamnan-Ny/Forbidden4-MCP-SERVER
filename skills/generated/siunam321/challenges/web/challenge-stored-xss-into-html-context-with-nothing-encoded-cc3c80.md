---
id: challenge-stored-xss-into-html-context-with-nothing-encoded-cc3c80
name: Stored XSS into HTML context with nothing encoded
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into HTML context with nothing encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [stored xss into html context with nothing encoded, xss, unknown, stored, html, context, nothing, encoded]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-dc3c767e1d8b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Stored XSS into HTML context with nothing encoded

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-dc3c767e1d8b.json` (`TECH-0DB299BF31FE0BB3`)
**Source validation:** `imported`

## When to use

- Stored XSS into HTML context with nothing encoded
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can view other posts: And we can leave a comment: Let's try to injection some HTML code in the comment field: As you can see, our input became a real HTML tag! Now, try to injection a JavaScript function called alert(): Now whoever view this post, they will trigger our alert() JavaScript function, as our comment has been stored to the web application's database! Documented artifact: test | 29 December 2022 Header1

### 2. Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave a comment: Let's try to injection some HTML code in the comment field: As you can see, our input became a real HTML tag! Now, try to injection a JavaScript function called alert(): Now whoever view this post, they will trigger our alert() JavaScript function, as our comment has been stored to the web application's database! Documented artifact: alert(document.domain)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
