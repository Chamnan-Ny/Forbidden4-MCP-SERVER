---
id: challenge-single-endpoint-race-conditions-59ebdf
name: Single-endpoint race conditions
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Single-endpoint race conditions! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [single-endpoint race conditions, csrf, unknown, single-endpoint, race, conditions]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-fd71970e576b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Single-endpoint race conditions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-fd71970e576b.json` (`TECH-81AFBE4BF9CF8165`)
**Source validation:** `imported`

## When to use

- Single-endpoint race conditions
- csrf
- Unknown

## Steps

### 1. Exploitation

Now, what if there's no session cookie in the /my-account/change-email POST endpoint? As you can see, it redirected us to the login page. Which means the change email function is tied to our session. Next, we can try to change email address to carlos@ginandjuice.shop and the test one in the normal way: As expected, we can only read the test one confirm email. Now, what if I send those requests in parallel? Oh! We won the race! Let's click the confirm email link! Then refresh our profile page: Ni

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
