---
id: challenge-imported-html-6248c7
name: Imported HTML (28c26d)
description: By inserting \r\n (URL encoded: %0d%0a ), we may inject arbitrary header value in the response.
category: pwn
triggers: [imported html, general, unknown, imported, html]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-1c79e8adde3c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-1c79e8adde3c.json` (`TECH-46DD1BBA770F4C7A`)
**Source validation:** `imported`

## When to use

- Imported HTML
- general
- Unknown

## Steps

### 1. Exploit

By inserting \r\n (URL encoded: %0d%0a ), we may inject arbitrary header value in the response.

```bash
# Inject "\r\nSet-Cookie: sessionid=123456" into the response header
/?origin=example%0d%0aSet-Cookie:%20SESSID%3d123456
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
