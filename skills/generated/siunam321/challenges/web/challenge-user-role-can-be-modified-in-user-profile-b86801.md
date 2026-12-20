---
id: challenge-user-role-can-be-modified-in-user-profile-b86801
name: User role can be modified in user profile
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role can be modified in user profile! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [user role can be modified in user profile, general, unknown, user, role, can, modified, profile]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8826710d022f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User role can be modified in user profile

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8826710d022f.json` (`TECH-AECCE773893B8F0E`)
**Source validation:** `imported`

## When to use

- User role can be modified in user profile
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In here, we can Update email. Let's intercept that request in Burp Suite's Repeater! It's sending a POST request to /my-account/change-email, and contain a JSON data with our supplied email address. Also, when we send the POST request, we can see the response is: Hmm... What if I set the roleid to 2?? Which is suppose to be user administrator! Now, let's try to go to the admin panel (/admin): We can access the admin panel!! Let's delete user carlos!! Documented artifact: { "username": "wiener", "email": "wiener@normal-user.net", "apikey": "Qvbkfk3gByoLDZrgkvPw43om5BsJC7nz", "roleid": 1 }

### 2. Exploitation (command 2)

Home page: Login as user wiener: In here, we can Update email. Let's intercept that request in Burp Suite's Repeater! It's sending a POST request to /my-account/change-email, and contain a JSON data with our supplied email address. Also, when we send the POST request, we can see the response is: Hmm... What if I set the roleid to 2?? Which is suppose to be user administrator! Now, let's try to go to the admin panel (/admin): We can access the admin panel!! Let's delete user carlos!! Documented artifact: { "email":"wiener@normal-user.net", "roleid": 2 }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
