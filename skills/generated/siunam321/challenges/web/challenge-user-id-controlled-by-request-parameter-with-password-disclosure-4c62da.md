---
id: challenge-user-id-controlled-by-request-parameter-with-password-disclosure-4c62da
name: User ID controlled by request parameter with password disclosure
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with password disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [user id controlled by request parameter with password disclo, general, unknown, user, controlled, request, parameter, password, disclosure]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-aea2f6dd0131
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User ID controlled by request parameter with password disclosure

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aea2f6dd0131.json` (`TECH-15D74AF3829E934E`)
**Source validation:** `imported`

## When to use

- User ID controlled by request parameter with password disclosure
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the previous labs, we found that the My account link is supplying an id GET parameter: This time however, we also can see we can update our own password, and it's prefilled in a masked input. Hmm... Can we inspect that password? Cool, we can see our own password. How about using the My account link to view another user's password? Like administrator: To do so, I'll use Burp Suite's Repeater: Now, we can view administrator' password! bdxywccjia4y27fb9yty. Let's

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
