---
id: challenge-broken-access-control-89e6b9
name: broken access control
description: We may be able to get access to the login-required pages.
category: pwn
triggers: [broken access control, general, unknown, broken, access, control]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-e2d46ab217e3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# broken access control

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-e2d46ab217e3.json` (`TECH-1DCF1BE330168FD1`)
**Source validation:** `imported`

## When to use

- broken access control
- general
- Unknown

## Steps

### 1. Cookie

We may be able to get access to the login-required pages.

```bash
Cookie: admin=true
Cookie: isAdmin=true
Cookie: access=1
Cookie: access=true
Cookie: login=true
Cookie: login=success

# Insert another user value
Cookie: session=
Cookie: access_token=
```

### 2. User Agent

Sometimes we can access another server by replacing the User Agent with the specific one.

```bash
User-Agent:
```

### 3. Access Page via SSRF

If there is another website that is owned by same orginazation, we may be able to see the target website with SSRF.

```bash
https://example.com?url=https://admin.example.com/
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
