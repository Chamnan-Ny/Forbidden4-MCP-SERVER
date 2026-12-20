---
id: challenge-reflected-xss-into-html-context-with-nothing-encoded-812bbc
name: Reflected XSS into HTML context with nothing encoded
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into HTML context with nothing encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into html context with nothing encoded, xss, unknown, reflected, html, context, nothing, encoded]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1bef26f1abb2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into HTML context with nothing encoded

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1bef26f1abb2.json` (`TECH-E0BE0EE71AA1BEFA`)
**Source validation:** `imported`

## When to use

- Reflected XSS into HTML context with nothing encoded
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: When we clicked the Search button, it'll send a GET request to /, with parameter search. Also, our input is reflected to the web page. Let's try to inject a JavaScript function called alert(): As you can see, we successfully injected a JavaScript that under attacker's control! Documented artifact: alert(document.domain)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
