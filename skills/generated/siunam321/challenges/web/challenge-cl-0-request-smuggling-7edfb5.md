---
id: challenge-cl-0-request-smuggling-7edfb5
name: CL.0 request smuggling
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: CL.0 request smuggling! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [cl.0 request smuggling, general, unknown, cl.0, request, smuggling]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-183adab87afd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CL.0 request smuggling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-183adab87afd.json` (`TECH-328FC99DE6CDB8BF`)
**Source validation:** `imported`

## When to use

- CL.0 request smuggling
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we see there is a "Admin panel": However, it's blocked. Maybe we can bypass that via HTTP request smuggling? In /, we can try to test CL.0 HTTP request smuggling. Request smuggling vulnerabilities are the result of discrepancies in how chained systems determine where each request starts and ends. This is typically due to inconsistent header parsing, leading to one server using a request's Content-Length and the other treating the message as chunked. However, it's pos Documented artifact: POST / HTTP/1.1 Host: 0ad000d80492cc59c16181d20040007a.web-security-academy.net Content-Type: application/x-www-form-urlencoded Content-Length: 0 GET /404pls HTTP/1.1 X-Foo: x

**Expected:** we see there is a "Admin panel": However, it's blocked.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
