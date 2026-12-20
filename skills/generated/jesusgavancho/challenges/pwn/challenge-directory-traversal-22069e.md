---
id: challenge-directory-traversal-22069e
name: directory traversal
description: If we want to test against the URL path not param, curl can be used with the option --path-as-is:
category: pwn
triggers: [directory traversal, general, unknown, directory, traversal]
tools: [curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-d171e05e315b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# directory traversal

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-d171e05e315b.json` (`TECH-DF6FF306AA43F176`)
**Source validation:** `imported`

## When to use

- directory traversal
- general
- Unknown

## Steps

### 1. Using Curl

If we want to test against the URL path not param, curl can be used with the option --path-as-is:

```bash
curl --path-as-is http://example.com/../../../../etc/passwd
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
