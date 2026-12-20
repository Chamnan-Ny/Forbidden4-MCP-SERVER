---
id: challenge-multistep-clickjacking-609f7a
name: Multistep clickjacking
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multistep clickjacking! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [multistep clickjacking, csrf, unknown, multistep, clickjacking]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-afedaaacd4b5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Multistep clickjacking

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-afedaaacd4b5.json` (`TECH-7BF1CD91C379F40F`)
**Source validation:** `imported`

## When to use

- Multistep clickjacking
- csrf
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: In here, we can delete our account. Let's craft a HTML file that fools the user into clicking the delete account button via Burp Suite's Clickbandit: Click "Start": Before click on the "Delete account", I'll turn on interception in Burp Suite, just in case we delete our account. Click "Delete account" button: In here, we can see there is a confirmation prompt. Let's click "Yes" button, and drop the request: Then click "Finish": After that, turn off transparency, and click "

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
