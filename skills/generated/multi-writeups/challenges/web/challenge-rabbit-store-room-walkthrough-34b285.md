---
id: challenge-rabbit-store-room-walkthrough-34b285
name: rabbit-store room walkthrough
description: Public write-up for rabbit-store room walkthrough.
category: web
triggers: [rabbit-store room walkthrough, ssrf, unknown, rabbit-store, room, walkthrough]
tools: [netcat, python, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: akewakbiru-thm-writeups-3f93bcd6f789
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# rabbit-store room walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `akewakbiru-thm-writeups-3f93bcd6f789.json` (`TECH-5F8EF07E99F582C7`)
**Source validation:** `imported`

## When to use

- rabbit-store room walkthrough
- ssrf
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** {"email":"admin2@cloudsite.thm2","subscription":"inactive","iat":1740473871,"exp":1740477471}

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** POST /api/register {"email":"admin2@cloudsite.thm2","subscription":"active","password":"pass"}

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
go run main.go # change the token to a valid JWT first
```

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: POST /api/docs { "url": "http://localhost:3000/api/docs" }

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: { "error": "username parameter is required" }

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Sorry, val, our chatbot server is currently under development.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
