---
id: challenge-clickjacking-with-form-input-data-prefilled-from-a-url-parameter-268465
name: Clickjacking with form input data prefilled from a URL parameter
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Clickjacking with form input data prefilled from a URL parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [clickjacking with form input data prefilled from a url param, csrf, unknown, clickjacking, form, input, data, prefilled, url, parameter]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-85a23e45937b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Clickjacking with form input data prefilled from a URL parameter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-85a23e45937b.json` (`TECH-8D8A55CF4B23F2D7`)
**Source validation:** `imported`

## When to use

- Clickjacking with form input data prefilled from a URL parameter
- csrf
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: In the previous lab, we successfully deleted victim's account when he/she clicked our "Click me" decoy. This time, we need to update victim's email address. First, we can prepopulating our evil email address via providing a GET parameter: Then, we can craft a fake website that tricks people to click on the "Update email" button. However, instead of crafting it manually, we can use Burp Suite's Clickbandit: Copy Clickbandit to clipboard: Paste it to developer tool: Click "St

```bash
/my-account?email=evil@attacker.com
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
