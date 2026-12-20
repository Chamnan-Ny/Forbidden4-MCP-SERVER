---
id: challenge-url-based-access-control-can-be-circumvented-5c9727
name: URL-based access control can be circumvented
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [url-based access control can be circumvented, general, unknown, url-based, access, control, can, circumvented]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ac215df52450
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# URL-based access control can be circumvented

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ac215df52450.json` (`TECH-07CF360A9495ED5F`)
**Source validation:** `imported`

## When to use

- URL-based access control can be circumvented
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can there is an Admin panel. Let's try to access it: Hmm... Access denied. In the lab background, it said: The back-end application is built on a framework that supports the X-Original-URL header. With that said, we can use Burp Suite to intercept a GET request to /, and add the X-Original-URL HTTP header! Note: If you add the X-Original-URL in the second line, Burp Suite won't hang. Let's forward that request! This time, we see Not Found, which indicates that the back-end

**Expected:** we see Not Found, which indicates that the back-end is processing the X-Original-URL header!! Now, let's change the X-Original-URL value to /admin, and see what will happen: Yes!! We're successfully can see the admin panel.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
