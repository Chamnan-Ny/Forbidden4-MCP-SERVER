---
id: challenge-integrate-burp-request-and-sqlmap-118f93
name: integrate burp request and sqlmap
description: 1. Right click on the request field in Burp Suite. 2. Click "Save item" or "Copy to file" to download the request state. 3. Save as "request.txt" (this is arbitrary name).
category: pwn
triggers: [integrate burp request and sqlmap, general, unknown, integrate, burp, request, sqlmap]
tools: [burpsuite, sqlmap, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-4dc3a4afd680
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# integrate burp request and sqlmap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-4dc3a4afd680.json` (`TECH-CE5BB5ACB80DEBC9`)
**Source validation:** `imported`

## When to use

- integrate burp request and sqlmap
- general
- Unknown

## Steps

### 1. Using Request File in SQLmap

After downloading the request file in Burp Suite as the previous section, we can use when running SQLmap. By the way, we can see what SQLmap send payloads to websites by adding the --proxy flag.

```bash
sqlmap -r request.txt
```

### 2. Using Request File in SQLmap (command 2)

After downloading the request file in Burp Suite as the previous section, we can use when running SQLmap. By the way, we can see what SQLmap send payloads to websites by adding the --proxy flag.

```bash
# 8080 is the default port of Burp Suite
sqlmap -r request.txt --proxy http://127.0.0.1:8080
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
