---
id: challenge-logon-96570a
name: logon
description: Welcome to my another writeup! In this picoGym challenge, you'll learn: Exploiting Broken Access Control (BAC)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [logon, general, unknown]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a9fb8fc1ad29
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# logon

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a9fb8fc1ad29.json` (`TECH-E8682571782FABE4`)
**Source validation:** `imported`

## When to use

- logon
- general
- Unknown

## Steps

### 1. Enumeration

Home page: View source page: In here, we see the home page has a login form. When when clicked on the "Sign In" button, it'll send a POST request to /login, with parameter user, password. In the challenge's description, it said: "Can you login as Joe and find what they've been looking at?" Now, we can try to login: Burp Suite HTTP history: When we sent a POST request to /login, it'll redirect us to /flag, and set 3 new cookies: password, username, admin.

**Expected:** [...] [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
