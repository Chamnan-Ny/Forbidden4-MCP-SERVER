---
id: challenge-multi-endpoint-race-conditions-416970
name: Multi-endpoint race conditions
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multi-endpoint race conditions! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [multi-endpoint race conditions, csrf, unknown, multi-endpoint, race, conditions]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8b97c71ac2ce
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Multi-endpoint race conditions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8b97c71ac2ce.json` (`TECH-83D3C701F58B9486`)
**Source validation:** `imported`

## When to use

- Multi-endpoint race conditions
- csrf
- Unknown

## Steps

### 1. Exploitation

How about the process of buying gift cards? In there, we can test for hidden multi-step sequences in POST endpoint /cart and /cart/checkout. In practice, a single request may initiate an entire multi-step sequence behind the scenes, transitioning the application through multiple hidden states that it enters and then exits again before request processing is complete. We'll refer to these as "sub-states". If you can identify one or more HTTP requests that cause an interaction with the same data, y

```python
session['userid'] = user.userid
    if user.mfa_enabled:
        session['enforce_mfa'] = True
        # generate and send MFA code to user
        # redirect browser to MFA code entry form
```

## Placeholders to review

`MFA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
